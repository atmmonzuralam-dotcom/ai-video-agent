import streamlit as st
import google.generativeai as genai
import requests
import edge_tts
import asyncio
import os
import re
import json
import urllib.parse
import numpy as np
from PIL import Image

# MoviePy আধুনিক ও পূর্ববর্তী ভার্সন হ্যান্ডলিং
try:
    from moviepy import ImageClip, VideoFileClip, AudioFileClip, concatenate_videoclips, CompositeVideoClip
except (ImportError, ModuleNotFoundError):
    from moviepy.editor import ImageClip, VideoFileClip, AudioFileClip, concatenate_videoclips, CompositeVideoClip

# পেজ কনফিগারেশন ও ডার্ক সাইবারনেটিক ডিজাইন
st.set_page_config(page_title="US Viral AI Video Studio Pro v5", page_icon="🎬", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #090d16; color: #f1f5f9; }
    .stButton>button { 
        background: linear-gradient(135deg, #2563eb, #7c3aed); 
        color: white; border: none; border-radius: 12px; height: 50px; font-weight: bold; width: 100%;
        box-shadow: 0 4px 15px rgba(124, 58, 237, 0.4);
    }
    .metric-card { 
        background: rgba(15, 23, 42, 0.85); border: 1px solid rgba(51, 65, 85, 0.6); 
        padding: 16px; border-radius: 14px; 
    }
    </style>
""", unsafe_allow_html=True)

st.title("🎬 US Viral AI Video Automation Agent (PRO v5)")
st.caption("Auto Script • Ultra-Realistic Video Engine • Adam Deep Voice • US to BD Viral Matrix • Full SEO Suite")

# সাইডবার সেটিংস
with st.sidebar:
    st.header("⚙️ ইঞ্জিন ও এপিআই সেটিংস")
    gemini_key = st.text_input("🔑 Google Gemini API Key:", type="password")
    pexels_key = st.text_input("🎥 Pexels API Key (ফ্রি রিয়েল ভিডিওর জন্য):", type="password", help="Pexels.com থেকে সম্পূর্ণ ফ্রি API কী নিয়ে দিলে আসল স্টক ভিডিও ফুটেজ ডাউনলোড হবে। না দিলে AI Cinematic মোশনে রেন্ডার হবে।")
    
    st.markdown("---")
    video_format = st.selectbox("📐 ভিডিও অনুপাত (Ratio):", ["9:16 Vertical (Shorts/Reels/TikTok)", "16:9 Widescreen (YouTube Long)"])
    visual_mode = st.selectbox("🎥 ভিডিও তৈরির ভিজ্যুয়াল মোড:", [
        "Real B-roll / Photorealistic Documentary",
        "3D Disney/Pixar Animated Movie Style",
        "2D Vector Anime & Comic Aesthetic",
        "Hyper-Realistic 8K Cyberpunk Motion"
    ])
    
    voice_type = st.selectbox("🎙️ AI ভয়েস মডেল (US Native):", [
        ("en-US-ChristopherNeural", "Adam Style - Deep Authoritative (Viral Male)"),
        ("en-US-EricNeural", "Eric - Casual US Storyteller"),
        ("en-US-JennyNeural", "Jenny - High Retention Energetic Female")
    ], format_func=lambda x: x[1])

# ১. ভয়েসওভার তৈরির ফাংশন (Microsoft Neural Engine)
async def create_voiceover(text, voice_name, output_path):
    communicate = edge_tts.Communicate(text, voice_name)
    await communicate.save(output_path)

# ২. রিয়েল স্টক ভিডিও ডাউনলোড ফাংশন (Pexels API)
def fetch_real_stock_video(query, width, height, output_path, pexels_token):
    if not pexels_token:
        return False
    try:
        orientation = "portrait" if height > width else "landscape"
        headers = {"Authorization": pexels_token}
        url = f"https://api.pexels.com/videos/search?query={urllib.parse.quote(query)}&per_page=1&orientation={orientation}"
        res = requests.get(url, headers=headers, timeout=15).json()
        if res.get("videos") and len(res["videos"]) > 0:
            video_files = res["videos"][0]["video_files"]
            best_file = max(video_files, key=lambda f: f.get("width", 0))
            v_url = best_file["link"]
            v_data = requests.get(v_url, timeout=30).content
            with open(output_path, "wb") as f:
                f.write(v_data)
            return True
    except Exception:
        pass
    return False

# ৩. এআই ইমেজ ও মোশন ব্যাকআপ (Pollinations 4K Engine)
def generate_cinematic_visual(prompt, width, height, output_path):
    safe_prompt = urllib.parse.quote(f"{prompt}, 8k, cinematic lighting, masterpiece, no text, no watermark")
    url = f"https://image.pollinations.ai/prompt/{safe_prompt}?width={width}&height={height}&nologo=true"
    res = requests.get(url, timeout=30)
    if res.status_code == 200:
        with open(output_path, "wb") as f:
            f.write(res.content)
        return True
    return False

# ইনপুট সেকশন
col1, col2 = st.columns(2)
with col1:
    niche = st.selectbox("🎯 Target US High-CPM Niche:", [
        "Personal Finance & Investing ($25-$50 CPM)",
        "AI, Tech & Modern Gadgets ($18-$35 CPM)",
        "US Real Estate & Luxury ($20-$40 CPM)",
        "Health, Longevity & Biohacking ($15-$30 CPM)",
        "True Crime & Deep Documentary ($12-$22 CPM)",
        "Dark Stoic Psychology & Mindset ($10-$20 CPM)"
    ])
with col2:
    topic = st.text_input("💡 Video Topic or Script Idea:", placeholder="e.g., The 1% Investment Rule Nobody Tells You")

if st.button("⚡ Run Full Automated Video Agent"):
    if not gemini_key:
        st.error("অনুগ্রহ করে সাইডবারে আপনার Google Gemini API Key দিন!")
    elif not topic:
        st.warning("ভিডিওর জন্য একটি টপিক বা ধারণা লিখুন!")
    else:
        width, height = (1080, 1920) if "9:16" in video_format else (1920, 1080)
        
        # Gemini কনফিগারেশন
        genai.configure(api_key=gemini_key)
        model = genai.GenerativeModel("gemini-1.5-flash")

        with st.spinner("🧠 ধাপ ১/৪: হাই-রিটেনশন স্ক্রিপ্ট, সিন প্ল্যানার ও এসইও তৈরি হচ্ছে..."):
            ai_prompt = f"""
            You are a World-Class US YouTube & Meta Video Automation Producer.
            Create a highly viral, synchronized 3-scene video script for:
            Niche: {niche}
            Topic: {topic}

            Format reply EXACTLY as follows:
            [SCENE_1_QUERY] 2-word stock video search query (e.g., 'money vault' or 'luxury house')
            [SCENE_1_IMG_PROMPT] Highly detailed photorealistic visual prompt for scene 1
            [SCENE_1_VOICE] High-hook viral opening line (max 15 words)
            [SCENE_2_QUERY] 2-word stock video query for body
            [SCENE_2_IMG_PROMPT] Highly detailed visual prompt for scene 2
            [SCENE_2_VOICE] Intriguing body narration line (max 20 words)
            [SCENE_3_QUERY] 2-word stock video query for conclusion
            [SCENE_3_IMG_PROMPT] Highly detailed visual prompt for scene 3
            [SCENE_3_VOICE] Powerful call-to-action closing line (max 15 words)
            [THUMBNAIL_PROMPT] Cinematic, clickbait thumbnail prompt
            [VIRAL_SCORE] Estimated viral reach percentage (e.g. 96%)
            [EST_CPM] Estimated US CPM range
            [EST_RPM] Estimated US RPM range
            [US_SCHEDULE] Peak US Time in EST (e.g. Monday • 02:00 PM EST)
            [BD_SCHEDULE] Best Bangladesh Post Time in BST (e.g. মঙ্গলবার • রাত ০১:০০ টা BST)
            [SCHEDULE_REASON] Bengali explanation why this time is viral
            [TITLE] Clickbait Title with power words
            [DESCRIPTION] SEO-rich description with keywords
            [TAGS] 10 high-ranking comma-separated tags
            [HASHTAGS] 5 trending hashtags
            """
            response = model.generate_content(ai_prompt).text

            # ভেরিয়েবল এক্সট্রাক্ট করা
            def parse_tag(tag):
                match = re.search(rf"\[{tag}\](.*?)(?=\[\w+\]|$)", response, re.DOTALL)
                return match.group(1).strip() if match else ""

            scenes = []
            for i in range(1, 4):
                sq = parse_tag(f"SCENE_{i}_QUERY")
                si = parse_tag(f"SCENE_{i}_IMG_PROMPT")
                sv = parse_tag(f"SCENE_{i}_VOICE")
                scenes.append({"query": sq, "img": si, "voice": sv})

            thumb_prompt = parse_tag("THUMBNAIL_PROMPT")
            viral_score = parse_tag("VIRAL_SCORE") or "95%"
            est_cpm = parse_tag("EST_CPM") or "$28.50"
            est_rpm = parse_tag("EST_RPM") or "$12.40"
            us_time = parse_tag("US_SCHEDULE")
            bd_time = parse_tag("BD_SCHEDULE")
            bd_reason = parse_tag("SCHEDULE_REASON")
            title = parse_tag("TITLE")
            desc = parse_tag("DESCRIPTION")
            tags = parse_tag("TAGS")
            hashtags = parse_tag("HASHTAGS")

        video_clips = []
        progress = st.progress(0)

        # ধাপ ২: ভয়েস ও ভিজ্যুয়াল অ্যাসেট জেনারেশন
        for idx, sc in enumerate(scenes):
            st.spinner(f"🎥 ধাপ ২/৪: সিন #{idx+1} এর রিয়েল মোশন ফুটেজ ও ভয়েসওভার সিঙ্ক করা হচ্ছে...")
            audio_path = f"scene_audio_{idx}.mp3"
            visual_path = f"scene_visual_{idx}.mp4" if pexels_key else f"scene_visual_{idx}.jpg"
            
            # অডিও তৈরি
            asyncio.run(create_voiceover(sc["voice"], voice_type[0], audio_path))
            audio_clip = AudioFileClip(audio_path)
            duration = audio_clip.duration

            # রিয়েল ভিডিও স্টক নামানোর চেষ্টা করা (অথবা AI ভিজ্যুয়াল)
            is_stock = False
            if pexels_key:
                is_stock = fetch_real_stock_video(sc["query"], width, height, visual_path, pexels_key)
            
            if not is_stock:
                img_path = f"scene_img_{idx}.jpg"
                generate_cinematic_visual(f"{sc['img']}, {visual_mode}", width, height, img_path)
                clip = ImageClip(img_path)
            else:
                clip = VideoFileClip(visual_path).subclip(0, min(duration, 8))

            # আধুনিক MoviePy ভার্সন কম্প্যাটিবিলিটি
            if hasattr(clip, "with_duration"):
                clip = clip.with_duration(duration).with_audio(audio_clip)
            else:
                clip = clip.set_duration(duration).set_audio(audio_clip)

            # সাইজ অ্যাডজাস্টমেন্ট
            clip = clip.resize((width, height))
            video_clips.append(clip)
            progress.progress((idx + 1) / 4)

        # থাম্বনেইল জেনারেট করা
        thumb_file = "viral_thumbnail.jpg"
        generate_cinematic_visual(f"{thumb_prompt}, 8k, clickbait masterpiece", 1280, 720, thumb_file)
        progress.progress(1.0)

        # ধাপ ৩: সম্পূর্ণ ভিডিও রেন্ডারিং
        final_video_path = "US_Viral_Video_Final.mp4"
        with st.spinner("🎞️ ধাপ ৩/৪: অডিও-ভিডিও মার্জ এবং 1080p ফুল এইচডি এনকোডিং হচ্ছে..."):
            final_composite = concatenate_videoclips(video_clips, method="compose")
            final_composite.write_videofile(
                final_video_path, fps=24, codec="libx264", audio_codec="aac",
                preset="fast", threads=4
            )

        st.success("🎉 আপনার ফুল এইচডি রিয়েল মোশন ভিডিও প্রস্তুত!")

        # ভিডিও এবং থাম্বনেইল প্লেয়ার
        st.markdown("---")
        p_col1, p_col2 = st.columns([1.5, 1])

        with p_col1:
            st.subheader("📺 প্রস্তুতকৃত ফাইনাল ভিডিও")
            st.video(final_video_path)
            with open(final_video_path, "rb") as f:
                st.download_button("⬇️ Download Full HD Video (MP4)", f, file_name="US_Viral_Video.mp4", mime="video/mp4")

        with p_col2:
            st.subheader("🖼️ এআই থাম্বনেইল (High CTR)")
            st.image(thumb_file, use_column_width=True)
            with open(thumb_file, "rb") as f:
                st.download_button("⬇️ Download High CTR Thumbnail", f, file_name="Thumbnail.jpg", mime="image/jpeg")

        # US ভাইরাল মেট্রিক্স এবং বাংলাদেশ সময়সূচি
        st.markdown("---")
        st.subheader("📈 US Viral Posting Matrix & Revenue Projection")
        
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("🔥 Viral Potential", viral_score)
        m2.metric("💰 Estimated US CPM", est_cpm)
        m3.metric("💵 Estimated US RPM", est_rpm)
        m4.metric("🕒 Optimal US Slot", us_time)

        st.markdown(f"""
        <div class="metric-card">
            <h4 style="color: #10b981; margin:0 0 8px 0;">🇧🇩 বাংলাদেশ আপলোড শিডিউল (সবচেয়ে বেশি ভাইরাল হওয়ার সময়):</h4>
            <p style="font-size: 16px; font-weight: bold; color: #f8fafc; margin: 0;">{bd_time}</p>
            <p style="font-size: 13px; color: #94a3b8; margin-top: 6px;">{bd_reason}</p>
        </div>
        """, unsafe_allow_html=True)

        # কমপ্লিট এসইও কিট
        st.markdown("---")
        st.subheader("📋 YouTube & Facebook Ready-to-Publish SEO Suite")
        with st.expander("📌 Title, Description, Tags ও Hashtags কপি করতে ক্লিক করুন", expanded=True):
            st.text_input("Click-Optimized Title:", title)
            st.text_area("SEO Ranked Description:", desc, height=130)
            st.text_input("High-Traffic Tags:", tags)
            st.text_input("Trending Hashtags:", hashtags)
