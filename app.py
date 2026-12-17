import gradio as gr

CUSTOM_CSS = """
.gradio-container {max-width: 1120px !important; margin: auto !important;}
#hero {padding: 28px; border: 1px solid #34345f; border-radius: 20px;
       background: radial-gradient(circle at 85% 10%, #30236a 0, #17152e 38%, #10121e 78%);}
#hero h1 {font-size: 2.2rem; margin-bottom: 8px;}
#hero p {color: #c7c9e8; max-width: 760px;}
.status-note {border: 1px solid #44436f; border-radius: 12px; padding: 12px;
              background: #17182a; color: #d8d9f5;}
"""

INTRO = """
<div id="hero">
  <h1>Skill Cartel <span style="color:#9b8cff">Video Studio</span></h1>
  <p>Explore three AI video workflows in one clean workspace. This public build is an
  educational prototype while GPU inference and model access are being evaluated.</p>
  <p><strong>Experimental demo:</strong> requests are validated in the interface only.
  No video is generated or uploaded to a third-party model by this prototype.</p>
</div>
"""

def validate_request(mode: str, prompt: str, media_path: str | None):
    prompt = (prompt or "").strip()
    if not prompt:
        return "Add a prompt or describe the transformation you want."
    if mode == "Image to video" and not media_path:
        return "Choose an image first. Supported formats: PNG, JPG, or WEBP."
    if mode == "Video to video" and not media_path:
        return "Choose a source video first. Supported formats: MP4, MOV, or WEBM."
    return (
        "Request validated locally. GPU inference is not connected in this public "
        "prototype yet, so no generation has started. This demo does not upload "
        "your selected media to a model provider."
    )

with gr.Blocks(
    theme=gr.themes.Soft(
        primary_hue="violet",
        secondary_hue="blue",
        neutral_hue="slate",
    ),
    css=CUSTOM_CSS,
    title="Skill Cartel Video Studio Demo",
) as demo:
    gr.HTML(INTRO)
    gr.Markdown("### Choose a workflow")

    with gr.Tabs():
        with gr.Tab("✦ Text to video"):
            gr.Markdown("Turn a written scene description into a video.")
            t_prompt = gr.Textbox(
                label="Describe your video",
                placeholder="A cinematic aerial view of a futuristic city at blue hour...",
                lines=4,
            )
            t_ratio = gr.Dropdown(
                ["16:9", "9:16", "1:1"], value="16:9", label="Aspect ratio"
            )
            t_submit = gr.Button("Validate text-to-video request", variant="primary")
            t_status = gr.Markdown(elem_classes=["status-note"])
            t_submit.click(
                lambda p, r: validate_request("Text to video", p, None)
                + f" Selected aspect ratio: {r}.",
                inputs=[t_prompt, t_ratio],
                outputs=t_status,
            )

        with gr.Tab("▧ Image to video"):
            gr.Markdown("Explore how a still image could become a moving scene.")
            i_file = gr.File(
                label="Source image",
                file_types=[".png", ".jpg", ".jpeg", ".webp"],
                type="filepath",
            )
            i_prompt = gr.Textbox(
                label="Describe the motion",
                placeholder="Slow camera push-in; fabric and hair move gently in the breeze...",
                lines=4,
            )
            i_submit = gr.Button("Validate image-to-video request", variant="primary")
            i_status = gr.Markdown(elem_classes=["status-note"])
            i_submit.click(
                lambda p, f: validate_request("Image to video", p, f),
                inputs=[i_prompt, i_file],
                outputs=i_status,
            )

        with gr.Tab("⇄ Video to video"):
            gr.Markdown("Explore a future workflow for transforming an existing clip.")
            v_file = gr.File(
                label="Source video",
                file_types=[".mp4", ".mov", ".webm"],
                type="filepath",
            )
            v_prompt = gr.Textbox(
                label="Describe the transformation",
                placeholder="Give this clip a polished cinematic look with soft neon lighting...",
                lines=4,
            )
            v_submit = gr.Button("Validate video-to-video request", variant="primary")
            v_status = gr.Markdown(elem_classes=["status-note"])
            v_submit.click(
                lambda p, f: validate_request("Video to video", p, f),
                inputs=[v_prompt, v_file],
                outputs=v_status,
            )

    gr.Markdown(
        """
        ---
        **Privacy and limitations**

        - This is a standalone public learning demo, not the commercial Skill Cartel app.
        - Do not upload private, confidential, or sensitive media.
        - Files are only selected by the browser interface in this prototype; they are
          not sent to a model provider.
        - Real generation requires a compatible model, approved GPU capacity, and
          further testing for each workflow.
        """
    )

if __name__ == "__main__":
    demo.launch()
