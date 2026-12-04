# Gitee mirror

Public China entry: https://gitee.com/loopisme/witnis

## One-time setup

1. On Gitee (`loopisme`), create an empty public repo named `witnis` (no README).
2. Create a private token: Settings → Security → Private tokens  
   Scopes: `projects`, `pull_requests` (releases optional).
3. On GitHub `L00PLeGeNd/Witnis`:

```bash
gh secret set GITEE_TOKEN -R L00PLeGeNd/Witnis
```

4. Run **Actions → Gitee mirror → Run workflow**, or push to `master`.

Install path for Chinese users stays PyPI / `uvx` — Gitee is for browsing and trust, not a second package index.
