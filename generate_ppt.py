import json
from pptx import Presentation
from pptx.util import Inches
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE


def generate_ppt():

    prs = Presentation()

    with open("broll_plans/broll_plan.json", "r") as f:
        data = json.load(f)

    for item in data["broll_items"]:

        slide = prs.slides.add_slide(prs.slide_layouts[6])

        # Background
        background = slide.background
        background.fill.solid()
        background.fill.fore_color.rgb = RGBColor(10, 15, 35)

        # Title Banner
        banner = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            Inches(0.3),
            Inches(0.2),
            Inches(9),
            Inches(0.8)
        )

        banner.fill.solid()
        banner.fill.fore_color.rgb = RGBColor(0, 170, 255)
        banner.line.color.rgb = RGBColor(0, 170, 255)

        banner.text = "📊 " + item["title"]
        banner.text_frame.paragraphs[0].font.bold = True
        banner.text_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)

        colors = [
            RGBColor(0, 170, 255),
            RGBColor(120, 80, 255),
            RGBColor(0, 200, 140),
            RGBColor(255, 140, 0)
        ]

        positions = [
            (0.5, 1.5),
            (5.0, 1.5),
            (0.5, 3.3),
            (5.0, 3.3)
        ]

        content = item["content"]

        for i in range(min(4, len(content))):

            x, y = positions[i]

            card = slide.shapes.add_shape(
                MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
                Inches(x),
                Inches(y),
                Inches(4.2),
                Inches(1.5)
            )

            card.fill.solid()
            card.fill.fore_color.rgb = colors[i]
            card.line.color.rgb = colors[i]

            card.text = "✓ " + content[i]
            card.text_frame.paragraphs[0].font.bold = True
            card.text_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)

    prs.save("generated_slides/broll_slides.pptx")

    print("Professional infographic PPT created successfully")