from pathlib import Path
import traceback
from nicegui import ui
from app import analyze_patient

# ---------------------------------------------------------
# UPLOAD FOLDER — UNCHANGED
# ---------------------------------------------------------

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

uploaded = {
    "flair": None,
    "t1": None,
    "t1ce": None,
    "t2": None,
}

# ---------------------------------------------------------
# SAVE UPLOADED FILE — UNCHANGED
# ---------------------------------------------------------

async def save_file(e, key):
    path = UPLOAD_DIR / e.file.name
    await e.file.save(path)
    uploaded[key] = str(path)
    ui.notify(f"{key.upper()} uploaded successfully.")


# ---------------------------------------------------------
# RUN PIPELINE — UNCHANGED
# ---------------------------------------------------------

async def analyze():

    if None in uploaded.values():
        ui.notify(
            "Please upload all four MRI files.",
            color="negative",
        )
        return

    status.text = "Running pipeline..."

    try:
        result = analyze_patient(
            uploaded["flair"],
            uploaded["t1"],
            uploaded["t1ce"],
            uploaded["t2"]
        )

        status.text = "Analysis Complete"

        raw_image.set_source(result["raw_image"])
        overlay.set_source(result["overlay"])
        report_box.set_content(result["report"])

        ui.notify(
            "Analysis completed.",
            color="positive",
        )

    except Exception as ex:
        traceback.print_exc()
        status.text = "Pipeline Failed"

        report_box.set_content(
            f"""```text
{traceback.format_exc()}
```"""
        )


# ---------------------------------------------------------
# APPEARANCE
# ---------------------------------------------------------

ui.colors(
    primary="#9277B8",
    secondary="#E8B8C8",
    accent="#B8A4D8",
    positive="#79A98C",
    negative="#D97989",
)

ui.add_head_html("""
<style>
    body {
        background: #F8F5FC;
        font-family: 'Inter', 'Segoe UI', sans-serif;
        color: #40364F;
    }

    .main-container {
        max-width: 1250px;
        margin: auto;
        padding: 35px 25px;
    }

    .hero {
        background: linear-gradient(120deg, #E9DDF7, #F9E4ED);
        border: 1px solid #E8D9F0;
        border-radius: 24px;
        padding: 32px;
    }

    .section-card {
        background: white;
        border: 1px solid #EEE6F4;
        border-radius: 20px;
        padding: 24px;
        box-shadow: 0 5px 20px rgba(100, 75, 125, 0.06);
    }

    .upload-card {
        background: #FCFAFE;
        border: 1px dashed #CBB9DD;
        border-radius: 16px;
        padding: 18px;
        min-width: 220px;
        flex: 1;
    }

    .result-image {
        width: 100%;
        border-radius: 14px;
        background: #F5F1F8;
        border: 1px solid #EEE6F4;
    }

    .soft-button {
        border-radius: 12px;
        font-weight: 600;
        padding: 10px 28px;
    }

    .report-area {
        background: #FCFAFE;
        border-radius: 14px;
        padding: 20px;
        border: 1px solid #EEE6F4;
        width: 100%;
    }

    .subtitle {
        color: #82758F;
        font-size: 14px;
    }

    .q-uploader {
        width: 100%;
        background: transparent;
        box-shadow: none;
    }
</style>
""")


# ---------------------------------------------------------
# DASHBOARD
# ---------------------------------------------------------

with ui.column().classes("main-container w-full"):

    # HEADER

    with ui.row().classes("hero w-full items-center justify-between"):

        with ui.column().classes("gap-1"):
            ui.label("MEDICAL IMAGING • AI RESEARCH").classes(
                "text-xs font-bold tracking-widest text-purple-500"
            )

            ui.label("GBM Multimodal Analysis").classes(
                "text-3xl font-bold text-purple-950"
            )

            ui.label(
                "MRI segmentation and clinical report generation"
            ).classes("subtitle")

        ui.icon("radiology").classes(
            "text-6xl text-purple-400"
        )

    ui.element("div").classes("h-2")

    # UPLOAD SECTION

    with ui.column().classes("section-card w-full"):

        with ui.row().classes("items-center gap-2"):
            ui.icon("cloud_upload").classes("text-2xl text-purple-500")
            ui.label("Upload MRI Scans").classes(
                "text-xl font-bold text-purple-950"
            )

        ui.label(
            "Upload all four MRI modalities to begin the analysis."
        ).classes("subtitle")

        with ui.row().classes("w-full gap-4 flex-wrap"):

            with ui.column().classes("upload-card"):
                ui.icon("image").classes("text-2xl text-purple-400")
                ui.label("FLAIR").classes("font-bold text-purple-900")
                ui.label("Fluid Attenuated Inversion Recovery").classes(
                    "text-xs text-gray-500"
                )
                ui.upload(
                    label="Choose FLAIR file",
                    auto_upload=True,
                    on_upload=lambda e: save_file(e, "flair"),
                ).classes("w-full")

            with ui.column().classes("upload-card"):
                ui.icon("image").classes("text-2xl text-purple-400")
                ui.label("T1").classes("font-bold text-purple-900")
                ui.label("T1-weighted MRI").classes(
                    "text-xs text-gray-500"
                )
                ui.upload(
                    label="Choose T1 file",
                    auto_upload=True,
                    on_upload=lambda e: save_file(e, "t1"),
                ).classes("w-full")

            with ui.column().classes("upload-card"):
                ui.icon("image").classes("text-2xl text-purple-400")
                ui.label("T1CE").classes("font-bold text-purple-900")
                ui.label("T1 Contrast Enhanced").classes(
                    "text-xs text-gray-500"
                )
                ui.upload(
                    label="Choose T1CE file",
                    auto_upload=True,
                    on_upload=lambda e: save_file(e, "t1ce"),
                ).classes("w-full")

            with ui.column().classes("upload-card"):
                ui.icon("image").classes("text-2xl text-purple-400")
                ui.label("T2").classes("font-bold text-purple-900")
                ui.label("T2-weighted MRI").classes(
                    "text-xs text-gray-500"
                )
                ui.upload(
                    label="Choose T2 file",
                    auto_upload=True,
                    on_upload=lambda e: save_file(e, "t2"),
                ).classes("w-full")

        ui.separator().classes("my-2")

        with ui.row().classes("w-full items-center justify-between"):

            status = ui.label("Ready for analysis").classes(
                "text-sm font-medium text-gray-500"
            )

            ui.button(
                "Run Analysis",
                icon="auto_awesome",
                on_click=analyze,
            ).props("unelevated").classes(
                "soft-button bg-purple-500 text-white"
            )

    # RESULTS SECTION

    with ui.column().classes("section-card w-full"):

        with ui.row().classes("items-center gap-2"):
            ui.icon("monitor_heart").classes(
                "text-2xl text-purple-500"
            )
            ui.label("Segmentation Results").classes(
                "text-xl font-bold text-purple-950"
            )

        ui.label(
            "Visual comparison of the original scan and predicted segmentation."
        ).classes("subtitle")

        with ui.grid(columns=2).classes("w-full gap-5"):

            with ui.column().classes("w-full"):
                ui.label("Original MRI").classes(
                    "font-bold text-purple-900"
                )
                raw_image = ui.image().classes("result-image")

            with ui.column().classes("w-full"):
                ui.label("Segmentation Overlay").classes(
                    "font-bold text-purple-900"
                )
                overlay = ui.image().classes("result-image")

    # REPORT SECTION

    with ui.column().classes("section-card w-full"):

        with ui.row().classes("items-center gap-2"):
            ui.icon("description").classes(
                "text-2xl text-purple-500"
            )
            ui.label("Clinical Analysis Report").classes(
                "text-xl font-bold text-purple-950"
            )

        ui.label(
            "Generated report from the multimodal analysis pipeline."
        ).classes("subtitle")

        with ui.element("div").classes("report-area"):
            report_box = ui.markdown()

    # FOOTER

    with ui.row().classes("w-full justify-center"):
        ui.label(
            "GBM Multimodal Analysis System • AI-assisted research interface"
        ).classes("text-xs text-gray-400")


# ---------------------------------------------------------
# START APPLICATION
# ---------------------------------------------------------

ui.run(
    title="GBM Multimodal Analysis System",
    favicon="🧠",
)
