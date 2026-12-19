import streamlit as st
import google.generativeai as genai
import requests
import edge_tts
import asyncio
try:
    from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips
except (ImportError, ModuleNotFoundError):
    from moviepy import ImageClip, AudioFileClip, concatenate_videoclips
import os
import re

# পেজ কনফিগারেশন
st.set_page_config(page_title="AI Viral Video Generator Agent", page_icon="🎬", layout="wide")

# CSS স্টাইলিং
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stButton>button { background-color: #ff4b4b; color: white; border-radius: 10px; height: 50px; font-weight: bold; width: 100%; }
    .metric-card { background-color: #1e222d; padding: 15px; border-radius: 10px; border-left: 5px solid #ff4b4b; margin-bottom: 15px; }
    </style>
""", unsafe_allow_html=True)

# টাইটেল ও হেডার
st.title("🎬 AI Video Automation Agent (US Viral Edition)")
st.caption("Auto Script + Voiceover + Visuals + SEO + US High CPM Schedule")

# সাইডবার কনফিগারেশন
with st.sidebar:
    st.header("⚙️ সিস্টেম সেটিংস")
    gemini_key = st.text_input("🔑 Google Gemini API Key দিন:", type="password")
    st.info("Google AI Studio থেকে ফ্রিতে API Key নিতে পারেন।")
    
    video_format = st.selectbox("📐 ভিডিও ফরম্যাট (Aspect Ratio):", ["9:16 (Shorts/Reels/TikTok)", "16:9 (YouTube Long)"])
    visual_style = st.selectbox("🎨 ভিজ্যুয়াল স্টাইল:", [
        "3D Disney Pixar Animation style, 8k, detailed",
        "Ultra-realistic cinematic film, 4k, photorealistic",
        "Classic 2D Cartoon vector art style",
        "Cyberpunk Anime aesthetic, vibrant"
    ])
    
    voice_type = st.selectbox("🎙️ ভয়েসওভার (US Native):", [
        ("en-US-ChristopherNeural", "US Male - Professional/Deep"),
        ("en-US-JennyNeural", "US Female - Energetic/Clear"),
        ("en-US-EricNeural", "US Male - Storyteller")
    ], format_func=lambda x: x[1])

# Helper ফাংশন: অডিও তৈরি
async def generate_audio(text, voice, filename):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(filename)

# Helper ফাংশন: ফ্রি ইমেজ তৈরি
def generate_image(prompt, width, height, filename):
    clean_prompt = prompt.replace(" ", "%20").replace("\n", "")
    url = f"https://image.pollinations.ai/prompt/{clean_prompt}?width={width}&height={height}&nologo=true"
    response = requests.get(url, timeout=30)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        return True
    return False

# মেইন ইনপুট ফর্ম
col1, col2 = st.columns(2)
with col1:
    niche = st.text_input("📌 Niche (কন্টেন্ট ক্যাটাগরি):", placeholder="যেমন: Dark Psychology, AI News, Space Facts")
with col2:
    topic = st.text_input("💡 Video Topic / Script Idea:", placeholder="যেমন: 3 Secrets to Control Any Conversation")

if st.button("🚀 তৈরি করুন ভাইরাল ভিডিও"):
    if not gemini_key:
        st.error("দয়া করে সাইডবারে আপনার Gemini API Key টি দিন!")
    elif not niche or not topic:
        st.warning("Niche এবং Topic দুটোই পূরণ করুন!")
    else:
        # রেজোলিউশন সেটআপ
        width, height = (1080, 1920) if "9:16" in video_format else (1920, 1080)

        # Gemini সেটআপ
        genai.configure(api_key=gemini_key)
        model = genai.GenerativeModel("gemini-1.5-flash")

        with st.spinner("🤖 ১/৪: ভাইরাল স্ক্রিপ্ট এবং এসইও তৈরি হচ্ছে..."):
            ai_prompt = f"""
            You are a viral YouTube automation agent. Create a 3-scene video for:
            Niche: {niche}
            Topic: {topic}

            Format your reply EXACTLY like this:
            [SCENE_1_IMG] Description of visual scene 1
            [SCENE_1_VOICE] Voiceover narration for scene 1 (catchy hook)
            [SCENE_2_IMG] Description of visual scene 2
            [SCENE_2_VOICE] Voiceover narration for scene 2 (body)
            [SCENE_3_IMG] Description of visual scene 3
            [SCENE_3_VOICE] Voiceover narration for scene 3 (call to action)
            [THUMBNAIL] Description of an ultra-high CTR clickbait thumbnail
            [TITLE] Clickbait high CTR title
            [DESCRIPTION] SEO rich description with timestamps and keywords
            [TAGS] 10 viral comma-separated tags
            [HASHTAGS] 5 trending hashtags
            [VIRAL_SCORE] Estimated viral probability percentage between 75% to 98%
            """
            response = model.generate_content(ai_prompt).text

            # ডেটা পার্সিং
            scenes = []
            for i in range(1, 4):
                img_p = re.search(rf"\[SCENE_{i}_IMG\](.*?)\[SCENE_{i}_VOICE\]", response, re.DOTALL)
                voice_p = re.search(rf"\[SCENE_{i}_VOICE\](.*?)(?=\[SCENE_{i+1}_IMG\]|\[THUMBNAIL\])", response, re.DOTALL)
                if img_p and voice_p:
                    scenes.append((img_p.group(1).strip(), voice_p.group(1).strip()))

            thumb_p = re.search(r"\[THUMBNAIL\](.*?)\[TITLE\]", response, re.DOTALL).group(1).strip()
            title = re.search(r"\[TITLE\](.*?)\[DESCRIPTION\]", response, re.DOTALL).group(1).strip()
            desc = re.search(r"\[DESCRIPTION\](.*?)\[TAGS\]", response, re.DOTALL).group(1).strip()
            tags = re.search(r"\[TAGS\](.*?)\[HASHTAGS\]", response, re.DOTALL).group(1).strip()
            hashtags = re.search(r"\[HASHTAGS\](.*?)\[VIRAL_SCORE\]", response, re.DOTALL).group(1).strip()
            viral_score = re.search(r"\[VIRAL_SCORE\](.*)", response, re.DOTALL).group(1).strip()

        # ইমেজ ও ভয়েস তৈরি
        video_clips = []
        progress_bar = st.progress(0)
        
        for idx, (img_prompt, voice_text) in enumerate(scenes):
            st.spinner(f"🎨 সিন {idx+1} এর ভিজ্যুয়াল ও অডিও তৈরি হচ্ছে...")
            audio_path = f"audio_{idx}.mp3"
            img_path = f"img_{idx}.jpg"
            
            # অডিও তৈরি
            asyncio.run(generate_audio(voice_text, voice_type[0], audio_path))
            
            # ইমেজ তৈরি
            full_img_prompt = f"{img_prompt}, {visual_style}"
            generate_image(full_img_prompt, width, height, img_path)

            # ক্লিপ মার্চ
            audio_clip = AudioFileClip(audio_path)
            img_clip = ImageClip(img_path).set_duration(audio_clip.duration)
            img_clip = img_clip.set_audio(audio_clip)
            video_clips.append(img_clip)

            progress_bar.progress((idx + 1) / 4)

        # থাম্বনেইল তৈরি
        thumb_file = "thumbnail.jpg"
        generate_image(f"{thumb_p}, High CTR, masterpiece, 8k", 1280, 720, thumb_file)
        progress_bar.progress(1.0)

        # ভিডিও রেন্ডারিং
        with st.spinner("🎞️ সম্পূর্ণ ভিডিও একসাথে রেন্ডার হচ্ছে..."):
            final_video = concatenate_videoclips(video_clips, method="compose")
            output_file = "Viral_Video.mp4"
            final_video.write_videofile(output_file, fps=24, codec="libx264", audio_codec="aac")

        st.success("🎉 আপনার প্রফেশনাল ভিডিও তৈরি সম্পন্ন হয়েছে!")

        # রেজাল্ট প্রদর্শনী
        st.markdown("---")
        res_col1, res_col2 = st.columns([1.5, 1])

        with res_col1:
            st.subheader("📺 Generated Video")
            st.video(output_file)
            with open(output_file, "rb") as file:
                st.download_button("⬇️ Download Video (HD MP4)", file, file_name="Viral_Video.mp4", mime="video/mp4")

        with res_col2:
            st.subheader("🖼️ Generated Thumbnail")
            st.image(thumb_file, use_column_width=True)
            with open(thumb_file, "rb") as file:
                st.download_button("⬇️ Download Thumbnail", file, file_name="Thumbnail.jpg", mime="image/jpeg")

        # US ভাইরাল শিডিউল ও মেট্রিক্স
        st.markdown("---")
        st.subheader("📈 US Viral Posting Schedule & Strategy (Bangladesh Time)")
        
        m_col1, m_col2, m_col3 = st.columns(3)
        m_col1.metric("🔥 Viral Potential Score", viral_score)
        m_col2.metric("🎯 Best BD Upload Time (Shorts)", "সন্ধ্যা ৭:৩০ PM - রাত ৮:৩০ PM")
        m_col3.metric("💰 Best BD Upload Time (Long High CPM)", "রাত ১১:০০ PM - রাত ১২:৩০ AM")

        # এসইও কিট
        st.subheader("📋 YouTube/TikTok SEO Copy-Paste Kit")
        with st.expander("📌 Title, Description, Tags & Hashtags দেখুন", expanded=True):
            st.text_input("Title (কপি করতে ক্লিক করুন):", title)
            st.text_area("Description:", desc, height=120)
            st.text_input("Tags:", tags)
            st.text_input("Hashtags:", hashtags)
