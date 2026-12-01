# steadfast-media

Media hosting and the publishing engine for The Steadfast (@thesteadfast.co).

- **`engine/`** publishes reels to Instagram and YouTube Shorts through their official APIs and gathers
  Instagram, YouTube and TikTok metrics into one table. Start with [`engine/README.md`](engine/README.md).
- **`media` branch** holds the videos waiting to be published, served by GitHub Pages.
- Video files in the root of `main` are the older Metricool flow: each one is scheduled in Metricool
  from its raw URL and deleted in the Saturday cleanup once the post shows as published.
