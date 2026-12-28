"""Run P16 Table 1 using an external checkout of the upstream authors' code."""
import contextlib, hashlib, json, os, platform, subprocess, sys, time
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor

REV = 'd070e24d7295d31444f64d84f932c5ece5e3456a'
DATA = 'dataset/compas/compas-scores-two-years.csv'
SHA = 'd180e410066da845eceb452417fbf8b119633f05526bcb29ef2c5b546d8946c5'
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMBA_NUM_THREADS']:
    os.environ[key] = '1'
os.environ['MPLBACKEND'] = 'Agg'

def digest(path):
    return hashlib.sha256(path.read_bytes().replace(b'\r\n', b'\n')).hexdigest()

def fold(i, root, out):
    sys.path.insert(0, str(root))
    os.chdir(out)
    with open(f'fold-{i}.log','x',encoding='utf8',buffering=1) as log, contextlib.redirect_stdout(log):
        import numpy as np
        from sklearn.model_selection import KFold
        from xgboost import XGBClassifier
        from src.dataloader.unified_dataloader import load_dataset
        from src.fairshap import FairSHAP
        import src.fairshap as upstream
        import random
        np.random.seed(1)
        random.seed(1)
        raw, frame = load_dataset('compas')
        y = frame.pop('two_year_recid')
        tr, te = list(KFold(5,shuffle=True,random_state=1).split(frame))[i-1]
        if sys.argv[3]=='train_only':
            from sklearn.preprocessing import StandardScaler
            cols=['age','juv_fel_count','juv_misd_count','juv_other_count','priors_count']
            scaler=StandardScaler().fit(raw.iloc[tr][cols])
            frame[cols]=scaler.transform(raw[cols])
        X, test = frame.iloc[tr], frame.iloc[te]
        print(f'Fold {i} train={len(tr)} test={len(te)} features={X.shape[1]}')
        start = time.monotonic()
        checks = []
        truth = y.iloc[te].to_numpy()
        sex = test.sex.to_numpy()
        flipped = test.copy()
        flipped['sex'] = 1 - sex

        class LoggedXGB(XGBClassifier):
            fits = 0
            def fit(self, data, target, **kwargs):
                LoggedXGB.fits += 1
                n = LoggedXGB.fits
                print(f'{time.monotonic()-start:.3f}s fit {n} start n={len(data)}')
                self.set_params(n_jobs=1)
                super().fit(data,target,**kwargs)
                print(f'{time.monotonic()-start:.3f}s fit {n} complete trees={self.get_booster().num_boosted_rounds()}')
                # Verify all five aggregate scores independently, keeping rows in memory.
                pred = self.predict(test)
                dr = abs(self.predict_proba(test)[:,1]-self.predict_proba(flipped)[:,1]).mean()
                rates = []
                for group in [0,1]:
                    g = sex == group
                    rates.append([pred[g].mean(),pred[g & (truth==1)].mean(),
                                  truth[g & (pred==1)].mean()])
                checks.append([(pred==truth).mean(),dr,*abs(np.subtract(*rates))])
                return self
        upstream.XGBClassifier = LoggedXGB
        model = LoggedXGB(n_jobs=1).fit(X,y.iloc[tr])
        exp = FairSHAP(model,X,y.iloc[tr],test,y.iloc[te],'compas','NN')
        exp.run(ith_fold=i,threshold=0.05)
        import pandas as pd
        df = pd.read_csv(next(Path('saved_results/compas').glob(f'*_{i}-fold_results.csv')))
        assert len(df)==LoggedXGB.fits and len(df)>1
        np.testing.assert_allclose(df.iloc[:,1:].values,checks,atol=1e-7,rtol=0)
        print('All aggregate metrics independently verified for every fit')
        print(df.iloc[[0,-1]].to_string(index=False))
        print(f'Elapsed {time.monotonic()-start:.3f}s')
    return i

if __name__ == '__main__':
    root, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    def git(*args):
        return subprocess.check_output(['git','-C',str(root),*args],text=True).strip()
    assert git('rev-parse','HEAD') == REV and not git('status','--porcelain','--untracked-files=no')
    assert digest(root/DATA)==SHA
    out.mkdir(parents=True,exist_ok=False)
    settings = dict(scaling=sys.argv[3], upstream=REV, data_sha256=SHA, script_sha256=digest(Path(__file__)),
        python=platform.python_version(), system=platform.platform(), cpu=platform.processor(),
        seed=1, folds=5, shuffle=True, matching='NN', threshold=0.05, step=10,
        classifier='XGBClassifier defaults; n_jobs=1', OMP_NUM_THREADS=1)
    (out/'settings.json').write_text(json.dumps(settings,indent=2)+'\n')
    from importlib.metadata import version
    packages = ['numpy','pandas','xgboost','scikit-learn','shap','POT','numba','scipy','matplotlib','seaborn','llvmlite']
    (out/'requirements.txt').write_text(''.join(f'{k}=={version(k)}\n' for k in packages))
    with ProcessPoolExecutor(max_workers=min(5,os.cpu_count() or 1)) as pool:
        for i in pool.map(fold,range(1,6),[root]*5,[out]*5):
            print('Completed fold',i,flush=True)
