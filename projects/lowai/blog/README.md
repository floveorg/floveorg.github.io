# blog (lowAI · local flove copy)

Hugo source **and** built output for the lowAI blog, kept in
`projects/lowai/blog` inside the flove repo. The live site is deployed from the
separate **LowAiorg/web** repository at **https://lowai.org/blog/**; this copy is
for local editing, preview and history.

- **Theme:** `lowailite` — one stylesheet, zero JS, light/dark via the OS.
- **Hugo extended** is required.

## Write

```bash
hugo new posts/my-post.md    # starts draft: true
./build-blog.sh serve        # preview WITH drafts → http://localhost:1313/
```

- `draft: true` → not built. It stays in the repo; the flove repo is private,
  so the draft is not public.
- `draft: false` → included in the next build.

## Publish

```bash
./build-blog.sh build     # regenerate the built HTML in blog/ (production, no drafts)
./build-blog.sh publish   # build + commit + push blog/ in the flove repo
```

`publish` commits and pushes `blog/` to the containing flove repository. It does
**not** deploy lowai.org: the live site is built and pushed from
`LowAiorg/web` (`npm run build && npm run publish`).

## Structure

```
blog/
├── hugo.toml              # baseURL https://lowai.org/blog/, theme lowailite
├── content/posts/         # the posts (.md)
├── themes/lowailite/      # the theme (layouts + one CSS file)
├── archetypes/default.md  # new post: draft: true
├── build-blog.sh          # serve · build · publish
├── index.html, posts/, tags/…  # built HTML (committed)
└── README.md
```

Content licence: **CC BY-SA 4.0** unless a post says otherwise.
