import streamlit as st
import google.generativeai as genai
import requests
import edge_tts
import asyncio
import os
import re
import urllib.parse

# MoviePy ভার্সন কম্প্যাটিবিলিটি হ্যান্ডলার
try:
    from moviepy import ImageClip, AudioFileClip, concatenate_videoclips
except (ImportError, ModuleNotFoundError):
    from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips

# পেজ সেটআপ
st.set_page_config(page_title="AI Viral Video Agent", page_icon="🎬", layout="wide")

st.markdown("""
    <style>
    .stButton>button { background-color: #ff4b4b; color: white; border-radius: 8px; height: 50px; font-weight: bold; width: 100%; }
    .metric-box { background-color: #1e222d; padding: 15px; border-radius: 10px; margin-bottom: 10px; }
    </style>
""", unsafe_allow_html=True)

st.title("🎬 AI Video Automation Agent (US Viral Edition)")
st.caption("Auto Script + Voiceover + Free Visuals + SEO + US High CPM Schedule")

# সাইডবার
with st.sidebar:
    st.header("⚙️ সিস্টেম সেটিংস")
    gemini_key = st.text_input("🔑 Google Gemini API Key:", type="password")
    st.info("Google AI Studio থেকে ফ্রিতে API Key নেওয়া যায়।")
    
    video_format = st.selectbox("📐 ভিডিও ফরম্যাট (Ratio):", ["9:16 (Shorts/Reels/TikTok)", "16:9 (YouTube Long)"])
    visual_style = st.selectbox("🎨 ভিজ্যুয়াল স্টাইল:", [
        "3D Disney Pixar Animation style, highly detailed, 8k",
        "Ultra-realistic cinematic film, photorealistic, 4k",
        "Classic 2D Cartoon vector art style",
        "Cyberpunk anime vibrant aesthetic"
    ])
    
    voice_choice = st.selectbox("🎙️ ভয়েসওভার (US Native):", [
        ("en-US-ChristopherNeural", "US Male - Deep/Authoritative"),
        ("en-US-JennyNeural", "US Female - Energetic/Clear"),
        ("en-US-EricNeural", "US Male - Casual/Storyteller")
    ], format_func=lambda x: x[1])

# অডিও তৈরির ফাংশন
async def create_voice(text, voice_id, output_path):
    communicate = edge_tts.Communicate(text, voice_id)
    await communicate.save(output_path)

# ফ্রি ইমেজ তৈরির ফাংশন (Pollinations AI)
def create_image(prompt, width, height, output_path):
    safe_prompt = urllib.parse.quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{safe_prompt}?width={width}&height={height}&nologo=true"
    res = requests.get(url, timeout=40)
    if res.status_code == 200:
        with open(output_path, "wb") as f:
            f.write(res.content)
        return True
    return False

# মেইন ইনপুট
c1, c2 = st.columns(2)
with c1:
    niche = st.text_input("📌 কন্টেন্ট Niche:", placeholder="যেমন: Dark Psychology, AI Tools, Space Mystery")
with c2:
    topic = st.text_input("💡 ভিডিওর মূল টপিক:", placeholder="যেমন: 3 Secrets That Make People Respect You")

if st.button("🚀 তৈরি করুন ভাইরাল ভিডিও"):
    if not gemini_key:
        st.error("দয়া করে সাইডবারে আপনার Gemini API Key টি দিন!")
    elif not niche or not topic:
        st.warning("Niche এবং Topic দুটোই পূরণ করুন!")
    else:
        # রেজোলিউশন নির্ধারণ
        width, height = (1080, 1920) if "9:16" in video_format else (1920, 1080)
        
        # Gemini AI সেটআপ
        genai.configure(api_key=gemini_key)
        model = genai.GenerativeModel("gemini-1.5-flash")

        with st.spinner("🤖 স্ক্রিপ্ট ও ভাইরাল মেটাডেটা তৈরি হচ্ছে..."):
            prompt = f"""
            You are a viral YouTube shorts automation creator. Create a 3-scene video for:
            Niche: {niche}
            Topic: {topic}

            Output EXACTLY format:
            [SCENE_1_IMG] Visual prompt for scene 1
            [SCENE_1_VOICE] Voiceover line for scene 1
            [SCENE_2_IMG] Visual prompt for scene 2
            [SCENE_2_VOICE] Voiceover line for scene 2
            [SCENE_3_IMG] Visual prompt for scene 3
            [SCENE_3_VOICE] Voiceover line for scene 3
            [THUMBNAIL] Viral thumbnail image prompt
            [TITLE] Highly clickable Title
            [DESC] High SEO YouTube Description
            [TAGS] 10 comma separated tags
            [HASHTAGS] 5 trending hashtags
            [SCORE] Viral Score in percentage (e.g. 91%)
            """
            response = model.generate_content(prompt).text

            # টেক্সট ফিল্টারিং
            scenes = []
            for i in range(1, 4):
                img_m = re.search(rf"\[SCENE_{i}_IMG\](.*?)\[SCENE_{i}_VOICE\]", response, re.DOTALL)
                voice_m = re.search(rf"\[SCENE_{i}_VOICE\](.*?)(?=\[SCENE_{i+1}_IMG\]|\[THUMBNAIL\])", response, re.DOTALL)
                if img_m and voice_m:
                    scenes.append((img_m.group(1).strip(), voice_m.group(1).strip()))

            def extract_val(tag_name, end_tag):
                m = re.search(rf"\[{tag_name}\](.*?)(?=\[{end_tag}\]|$)", response, re.DOTALL)
                return m.group(1).strip() if m else "N/A"

            thumb_p = extract_val("THUMBNAIL", "TITLE")
            title = extract_val("TITLE", "DESC")
            desc = extract_val("DESC", "TAGS")
            tags = extract_val("TAGS", "HASHTAGS")
            hashtags = extract_val("HASHTAGS", "SCORE")
            score = extract_val("SCORE", "END")

        # সিন ও অডিও প্রসেসিং
        video_clips = []
        progress_bar = st.progress(0)

        for idx, (img_prompt, voice_text) in enumerate(scenes):
            st.spinner(f"🎬 সিন {idx+1} এর ভিডিও ও ভয়েস তৈরি হচ্ছে...")
            a_file = f"temp_audio_{idx}.mp3"
            i_file = f"temp_img_{idx}.jpg"

            # ভয়েস ও ইমেজ জেনারেশন
            asyncio.run(create_voice(voice_text, voice_choice[0], a_file))
            create_image(f"{img_prompt}, {visual_style}", width, height, i_file)

            # MoviePy দিয়ে ক্লিপ রেন্ডার (v1 ও v2 উভয়ের জন্য উপযোগী)
            audio = AudioFileClip(a_file)
            clip = ImageClip(i_file)
            
            # MoviePy version compatibility check
            if hasattr(clip, "with_duration"):
                clip = clip.with_duration(audio.duration).with_audio(audio)
            else:
                clip = clip.set_duration(audio.duration).set_audio(audio)

            video_clips.append(clip)
            progress_bar.progress((idx + 1) / 4)

        # থাম্বনেইল তৈরি
        thumb_file = "thumb.jpg"
        create_image(f"{thumb_p}, High CTR, 8k quality", 1280, 720, thumb_file)
        progress_bar.progress(1.0)

        # সম্পূর্ণ ভিডিও ফাইল তৈরি
        final_file = "Final_Viral_Video.mp4"
        with st.spinner("🎞️ HD কোয়ালিটিতে সম্পূর্ণ ভিডিও এক্সপোর্ট হচ্ছে..."):
            final_video = concatenate_videoclips(video_clips, method="compose")
            final_video.write_videofile(final_file, fps=24, codec="libx264", audio_codec="aac")

        st.success("🎉 আপনার ভিডিও সফলভাবে প্রস্তুত হয়েছে!")

        # ভিডিও ও থাম্বনেইল ডিসপ্লে
        v_col, t_col = st.columns([1.5, 1])
        with v_col:
            st.subheader("📺 প্রস্তুতকৃত ভিডিও")
            st.video(final_file)
            with open(final_file, "rb") as f:
                st.download_button("⬇️ Download Full Video (MP4)", f, file_name="Viral_Video.mp4", mime="video/mp4")

        with t_col:
            st.subheader("🖼️ তৈরি হওয়া থাম্বনেইল")
            st.image(thumb_file)
            with open(thumb_file, "rb") as f:
                st.download_button("⬇️ Download Thumbnail", f, file_name="Thumbnail.jpg", mime="image/jpeg")

        # US ভাইরাল পোস্টিং ক্যালকুলেটর
        st.markdown("---")
        st.subheader("📈 US Viral Schedule (বাংলাদেশ টাইম)")
        s1, s2, s3 = st.columns(3)
        s1.metric("🔥 Viral Potential", score)
        s2.metric("🎯 Best Upload Time (Shorts)", "সন্ধ্যা ৭:৩০ PM - রাত ৮:৩০ PM")
        s3.metric("💰 High CPM Slot (Long)", "রাত ১১:০০ PM - রাত ১২:৩০ AM")

        # এসইও কপি-পেস্ট কিট
        st.subheader("📋 Ready-to-use SEO Kit")
        with st.expander("📌 Title, Description, Tags ও Hashtags কপি করুন", expanded=True):
            st.text_input("Title:", title)
            st.text_area("Description:", desc, height=120)
            st.text_input("Tags:", tags)
            st.text_input("Hashtags:", hashtags)
