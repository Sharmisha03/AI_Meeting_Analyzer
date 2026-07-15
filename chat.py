import gradio as gr
import requests

API_URL = "http://127.0.0.1:8000/analyze"


def analyze(image):

    if image is None:
        return "Please upload a meeting screenshot."

    try:

        with open(image, "rb") as f:

            files = {
                "image": (
                    image,
                    f,
                    "image/png"
                )
            }

            response = requests.post(
                API_URL,
                files=files
            )

        if response.status_code == 200:
            return response.json()["analysis"]

        try:
            return response.json()["detail"]
        except:
            return response.text

    except Exception as e:
        return str(e)


with gr.Blocks(title="AI Meeting Analyzer") as demo:

    gr.Markdown("# 📊 AI Meeting Analyzer")

    gr.Markdown(
        "Upload a meeting screenshot and receive an AI-generated analysis."
    )

    image = gr.Image(
        type="filepath",
        label="Meeting Screenshot"
    )

    output = gr.Textbox(
        label="Meeting Analysis",
        lines=20
    )

    btn = gr.Button("Analyze Meeting")

    btn.click(
        fn=analyze,
        inputs=image,
        outputs=output
    )

demo.launch()