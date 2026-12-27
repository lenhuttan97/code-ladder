# Web

Static Next.js site for the lessons in `../tracks`, ordered by `../roadmap`.

```bash
npm install
npm run dev                      # http://localhost:3000
npm test && npm run typecheck
npm run build && npm run test:export
npm run link -- java/core/001    # path to paste into a video description
```

## Published links

Use `npm run link` before you paste a link, then commit `published-links.json`.
If that lesson is later renamed or renumbered, the build fails until `vercel.json`
redirects the old path:

```json
{ "source": "/java/core/001-old", "destination": "/java/core/001-new", "permanent": true }
```

## Diagrams

`npm run scenes` copies the flow and 3D scenes of the long videos into `content/scenes/`.
Run it where `video-engine/` exists (set `VIDEO_ENGINE` in a worktree), then commit the JSON.

A diagram goes under the lesson section it talks about, assuming the video follows the lesson.
When it does not, name the section by scene title in `content/scene-sections.json`.

## Video

Set `video.youtube` or `video.tiktok` in a lesson's front matter and redeploy.

## Deploy on Vercel

- Root Directory: `web`.
- Keep "Include source files outside of the Root Directory" on: the build reads `../tracks` and `../roadmap`.
- The project and account names must not contain the GitHub account name, because
  Vercel puts them in the generated URLs.
- Read Vercel's terms on commercial use before the channel earns money.
