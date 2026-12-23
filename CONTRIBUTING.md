# Contribution guidelines

Use a separate GitHub account for each contributor. For each experiment, keep the implementation, training logs and results together so a reader can trace each metric to its source.

## Each work session

1. Click **Fetch origin**, then **Pull origin** if offered. Agree who will edit shared files.
2. Work in your own paper folder. Keep actual code or an exported notebook, logs and metrics together. For simultaneous spreadsheet editing, use a single shared sheet and let one person export a snapshot.
3. In **Changes**, review the files. Exclude secrets, raw personal records and restricted PDFs. Review notebook outputs as well.
4. Write a message that describes what changed. Click **Commit to main** if main is your current branch, then **Push origin**. Verify the new commit on GitHub.
5. If someone pushed first, fetch and pull, resolve any overlapping edits together, test and push again. Avoid force-pushing over another person's work.

Useful messages when they describe the actual work include `Verify 12 paper links and record datasets`, `Add Paper 1 preprocessing and split`, and `Save Paper 2 run 01 logs and explain the metric gap`.

## GitHub Desktop references

- [Invite a collaborator](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository)
- [Clone a repository](https://docs.github.com/en/desktop/adding-and-cloning-repositories/cloning-a-repository-from-github-to-github-desktop)
- [Sync changes](https://docs.github.com/en/desktop/working-with-your-remote-repository-on-github-or-github-enterprise/syncing-your-branch-in-github-desktop)
- [Review, commit and push](https://docs.github.com/en/desktop/making-changes-in-a-branch/committing-and-reviewing-changes-to-your-project-in-github-desktop)
