---
title: Skill Cartel Video Studio Demo
emoji: 🎬
colorFrom: indigo
colorTo: blue
sdk: gradio
sdk_version: 5.49.1
app_file: app.py
python_version: 3.10
license: mit
---

# Skill Cartel Video Studio — Educational Demo

An open-source research and learning demo exploring AI-assisted video creation for the Skill Cartel project.

## Project goals

- Explore prompt-to-video generation on GPU-backed infrastructure.
- Develop a transparent, modular foundation for future image-to-video and video-to-video workflows.
- Demonstrate safe handling of uploaded media and clear generation status.
- Keep this educational Space completely separate from Skill Cartel's private commercial application.

## Important limitations

This repository is an experimental public demo, **not** the production Skill Cartel Video Studio. It does not authenticate Skill Cartel subscribers, access customer data, connect to the production Worker or Supabase project, or promise unlimited generation.

GPU availability and generation limits depend on the hosting platform and any approved grant. The demo must not be used to process private or sensitive media.

## Run locally

Python 3.10+ is recommended.

```bash
pip install -r requirements.txt
python app.py
```

A compatible NVIDIA GPU and model access may be required for actual inference. The app should still start in demo mode when GPU/model dependencies are unavailable.

## License

MIT. See [LICENSE](LICENSE).
