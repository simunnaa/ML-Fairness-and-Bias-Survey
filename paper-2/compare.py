"""Audit saved aggregate histories and compare them to FairSHAP Table 1."""
import sys, re
from pathlib import Path
import pandas as pd

metrics = ['accuracy','DR','DP','EO','PQP']
published = {
    'Baseline': ([.6698,.0883,.1548,.1243,.0492],[.0051,.0064,.0241,.0510,.0084]),
    'FairSHAP': ([.6609,.0629,.1326,.0985,.0452],[.0106,.0091,.0407,.0603,.0383])
}
out = Path(sys.argv[1])
rows = []
total = fits = 0
for i in range(1,6):
    log = (out/f'fold-{i}.log').read_text(encoding='utf8')
    tr,te = map(int,re.search(r'train=(\d+) test=(\d+)',log).groups())
    assert tr+te==7214
    total += te
    path, = (out/'saved_results/compas').glob(f'*_{i}-fold_results.csv')
    df = pd.read_csv(path).rename(columns=lambda c:c.removeprefix('new_'))
    assert df.action_number.iloc[0]=='original'
    count = sum(map(int,re.findall(r'There are (\d+) SHAP values greater',log)))
    assert df.action_number.iloc[1:].astype(int).tolist()==list(range(1,count,10))
    assert len(df)==log.count(' complete trees=')==log.count(' start n=')
    assert df[metrics].apply(lambda x:x.between(0,1)).all().all()
    fits += len(df)
    for method,row in zip(published,[df.iloc[0],df.iloc[-1]]):
        rows.append(dict(fold=i,method=method,train=tr,test=te,actions=row.action_number,
                         **row[metrics].to_dict()))
assert total==7214
data = pd.DataFrame(rows)
data.to_csv(out/'folds.csv',index=False)
results = []
for method,(means,sds) in published.items():
    subset = data[data.method==method]
    for metric,mean,sd in zip(metrics,means,sds):
        x = subset[metric]
        results.append(dict(method=method,metric=metric,published=mean,published_sd=sd,
                            reproduced=x.mean(),reproduced_sd=x.std(ddof=1),population_sd=x.std(ddof=0),difference=x.mean()-mean))
table = pd.DataFrame(results)
table.to_csv(out/'comparison.csv',index=False,float_format='%.8f')
print(f'{total} held-out samples, {fits} model fits')
print(table.to_string(index=False))

# Compare paired changes, keeping all folds visible.
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
fig,ax = plt.subplots(figsize=(10,5.3))
fig.subplots_adjust(left=.24,right=.94,top=.74,bottom=.19)
fig.text(.035,.915,'How FairSHAP changed predictions on COMPAS',fontsize=17,weight='bold',color='#122b42')
fig.text(.035,.845,'FairSHAP minus baseline  /  5 held-out folds  /  sex as the comparison attribute',fontsize=11,color='#405168')
a,b = [data[data.method==m].set_index('fold')[metrics] for m in published]
delta = (b-a)*100
reference = (np.array(published['FairSHAP'][0])-published['Baseline'][0])*100
ax.axvline(0,color='#54687a',lw=1)
for j,key in enumerate(metrics):
    y=4-j
    vals=delta[key]
    ax.plot([vals.min(),vals.max()],[y,y],color='#c0cdd6',lw=2,zorder=1)
    ax.scatter(vals,[y]*5,color='#91a4b8',s=32,zorder=2)
    ax.scatter(vals.mean(),y+.11,s=72,color='#00796c',zorder=4)
    ax.scatter(reference[j],y-.12,s=52,color='#c45919',marker='D',zorder=3)
ax.set_yticks(range(4,-1,-1),['Accuracy','Discriminative risk','Demographic parity gap','Equal opportunity gap','Precision gap'])
ax.set_ylim(-.5,4.5)
ax.tick_params(length=0,pad=8,labelcolor='#253c52')
ax.grid(axis='x',alpha=.18)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.legend(handles=[Line2D([],[],color=c,marker=m,ls='',label=l) for c,m,l in
    [('#00796c','o','Reproduced mean'),('#c45919','D','Published mean'),('#91a4b8','o','Individual fold')]],
    loc='lower left',bbox_to_anchor=(-.29,1),ncol=3,frameon=False)
fig.text(.035,.04,'Change in percentage points. Negative values mean lower accuracy, lower risk or a smaller gap.',fontsize=10,color='#405168')
fig.savefig(out/'changes.png',dpi=150)
