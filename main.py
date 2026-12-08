import os
import base64
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
import streamlit.components.v1 as components


load_dotenv()
api_key = os.getenv("GROQ_API")
VISION_MODEL = "qwen/qwen3.8-27b"

st.set_page_config(page_title="Image Captioner", page_icon="🖼️", layout="centered")

st.title("🖼️ Image Captioner")
st.subheader("Upload an image and get a detailed description")

uploaded_file = st.file_uploader(
    "Upload your image",
    type=["jpg", "jpeg", "png", "webp"]
)

if uploaded_file is not None:
    # Display the uploaded image
    st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)

    # Button to generate description
    if st.button("Generate Description", type="primary"):
        if not api_key:
            st.error("❌ GROQ_API key not found.")
        else:
            with st.spinner("Generating description..."):
                try:
                    # Convert image to base64
                    image_bytes = uploaded_file.getvalue()
                    base64_image = base64.b64encode(image_bytes).decode("utf-8")

                    # Determine mime type
                    mime_type = uploaded_file.type or "image/jpeg"

                    # Initialize Groq client
                    client = Groq(api_key=api_key)

                    # Call the vision model
                    response = client.chat.completions.create(
                        model=VISION_MODEL,
                        messages= [{
                                "role": "user",
                                "content": [{
                                        "type": "text",
                                    "text": (
                                       "Analyze the uploaded image carefully and generate an engaging, creative, "
                                        "and attractive social media caption based on its visual content. "
                                        "Understand the objects, people, activities, mood, setting, and overall "
                                        "theme of the image before writing the caption. "
                                        "Make the caption sound natural, expressive, and human-written, with an "
                                        "appropriate tone that connects with the audience. "
                                        "Include relevant emojis naturally to make the caption more engaging. "
                                        "Add 5-10 relevant and trending-style hashtags related to the image "
                                        "at the end of the caption. "
                                        "Keep the caption concise, meaningful, and ready to post on social media. "
                                        "Do not make assumptions about details that are not visible in the image. "
                                        "Do not provide multiple caption options, explanations, or titles. "
                                        "Output only the final social media caption with relevant emojis and hashtags."
                                    ),
                                        },
                                    {
                                        "type": "image_url",
                                        "image_url": {
                                            "url": f"data:{mime_type};base64,{base64_image}"
                                        },
                                    },
                                ],
                            }
                        ],
                        temperature=0.3,
                        max_completion_tokens=1024,
                    )

                    description = response.choices[0].message.content

                    st.markdown("### Description")

                    # Display the text with wrapping
                    st.markdown(
                        f"""
                        <div style="
                            padding: 15px;
                            border-radius: 8px;
                            white-space: pre-wrap;
                            word-wrap: break-word;
                            line-height: 1.6;
                            font-size: 15px;
                        ">
                        {description}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    # Working Copy button

                    components.html(
                        f"""
                        <button onclick="
                            navigator.clipboard.writeText(`{description.replace('`', '\\`').replace('"', '&quot;')}`);
                            this.innerText = 'Copied!';
                            setTimeout(() => this.innerText = 'Copy to clipboard', 2000);
                        "
                        style="
                            margin-top: 12px;
                            background-color: #4CAF50;
                            color: white;
                            border: none;
                            padding: 10px 18px 10px 18px;
                            border-radius: 6px;
                            cursor: pointer;
                            font-size: 14px;
                        ">
                            Copy to clipboard
                        </button>
                        """,
                        height=55
                    )

                except Exception as e:
                    st.error(f"Error generating description: {str(e)}")
else:
    st.info("👆 Please upload an image to get started.")