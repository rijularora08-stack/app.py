import gradio as gr

def analyze(audio):
    return (
        "Transcript will appear here",
        "Summary will appear here",
        "Emotion Analysis will appear here",
        "Speaker Identification will appear here"
    )

demo = gr.Interface(
    fn=analyze,
    inputs=gr.Audio(type="filepath", label="Upload Audio"),
    outputs=[
        gr.Textbox(label="Transcript"),
        gr.Textbox(label="Summary"),
        gr.Textbox(label="Emotion"),
        gr.Textbox(label="Speakers"),
    ],
    title="Speech Analytics Tool",
    description="Upload any audio file to analyze it."
)

demo.launch()
