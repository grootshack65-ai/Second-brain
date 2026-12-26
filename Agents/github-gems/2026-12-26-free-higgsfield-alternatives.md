# Free tools like Higgsfield - 2026-12-26

Groot asked for free tools like Higgsfield that run with Claude or GPT.

**A word on "VLM":** a VLM (vision language model) looks at pictures and answers questions about them. Claude and GPT already do that. Higgsfield makes videos, so the thing to search for is "AI video generator" or "text-to-video".

**How it fits together:** Claude or GPT writes the prompt and presses the button through a connector (MCP). A separate video model draws the clip on a graphics card (GPU). Free means using someone's free GPU time, or your own GPU.

**Is Higgsfield free with Claude?** No. A guide checked on 24 Dec 2026 says connecting needs a paid plan, from $19 a month, and the July free trial has ended.

## Free, no strong GPU needed
- **Hugging Face MCP**: works with Claude and ChatGPT. Community video apps (Spaces) with an MCP badge can be added as tools. A free account gets 5 minutes of GPU time a day. Queues and app quality vary.
- **Code-drawn video skills for Claude Code / Codex**: no video model, the AI writes code that draws the animation. Your own Claude or GPT usage still counts.
  - doorlessai/stickman-video-director (14,237 stars, MIT): stickman Shorts with voice and captions.
  - Vincentwei1021/anything2explainer (4,302 stars): narrated explainer videos.
  - haidrrrry/claude-remotion-skill (2,008 stars, MIT): motion graphics.

## Free if you have a strong NVIDIA GPU
- **ComfyUI + an MCP server**: Comfy-Org/comfy-mcp (447 stars, official) or artokun/comfyui-mcp (1,042 stars, MIT, says it works with Claude and ChatGPT).
- neuregex/freefield (2,490 stars, MIT): 120 Higgsfield-style apps, open models only. Runs on your GPU or on Modal (a rented GPU service).
- Lowest graphics memory listed for the models: CogVideoX-2B 4 GB (480p), Wan 2.2 5B 8 GB (720p), LTX-2.5 16 GB (with sound).

## Be careful
- synvia-corp/Open-Higgsfield (762 stars, MIT, has MCP): the app is free, but it lists Kling, Veo and Seedance, which are paid models. Check costs before adding a card.
- Many repos with "Higgsfield" in the name are only prompt packs that still need a paid Higgsfield plan.

## Not checked
Stars and descriptions are from GitHub search on 2026-12-26. The project pages were not opened and nothing was installed or tested.

## Sources
- https://huggingface.co/docs/hub/en/agents-mcp
- https://huggingface.co/docs/hub/en/spaces-mcp-servers
- https://huggingface.co/docs/hub/en/spaces-zerogpu
- https://better-design.com/blog/higgsfield-mcp
- https://www.thundercompute.com/blog/best-open-source-ai-video-generation-models
- https://openagentindex.com/mcp/comfy-mcp
