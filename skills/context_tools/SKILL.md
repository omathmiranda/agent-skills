---
name: context_tools
description: Light local tools that save context: extract clean text from a page, transcribe a public YouTube video, and search files without dumping everything into chat.
---

# Context tools

Installed in a dedicated venv (about 49 MB): trafilatura 2.4.0, youtube-transcript-api 1.2.6 and PySocks. Already present in most environments: ripgrep (`rg`), `jq`, `ffmpeg`, node. Do not install duplicates.

## When to use each

- **Long or dirty web page**: download with curl and extract only the text with trafilatura instead of pushing raw HTML into context. Tested: a Wikipedia page became clean local text.
  ```bash
  curl -sL "<url>" -o /tmp/page.html
  python3 -c "import trafilatura; print(trafilatura.extract(open('/tmp/page.html',encoding='utf-8',errors='ignore').read()))"
  ```
  For ordinary link reading, a normal page fetch stays the first route. Trafilatura is for when the page is large, repeated, or needs to become a file.
- **Public YouTube video**: transcript from captions, without downloading the video. Tested on a short public video, 6 segments.
  ```bash
  python3 -c "from youtube_transcript_api import YouTubeTranscriptApi; tr=YouTubeTranscriptApi().fetch('<video_id>'); print(' '.join(s.text for s in tr))"
  ```
  No public captions means saying there is no transcript instead of inventing one. Private or login-gated videos are out of scope.
- **Searching files and logs**: `rg` with a narrow pattern and `head`, never dump a whole file. JSON through `jq`, filtering only the fields needed.
- **PDFs and office documents**: use a documents skill. MarkItDown was evaluated and dropped here: with PDF extras the venv passed 298 MB because of onnxruntime, weight with no gain over what already exists.

## Limits

- None of this sends user data to a new service: trafilatura runs locally on an already-downloaded file, and transcription fetches public captions for the video the user points to.
- Update the venv only when something breaks, and record the change here.
