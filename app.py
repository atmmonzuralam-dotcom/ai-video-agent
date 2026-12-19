import streamlit as st
import requests
import edge_tts
import asyncio
import os
import re
import urllib.parse
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# MoviePy ইমপোর্ট হ্যান্ডলিং
try:
    from moviepy import ImageClip, AudioFileClip, concatenate_videoclips
except (ImportError, ModuleNotFoundError):
    from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips

# পেজ কনফিগারেশন
st.set_page_config(page_title="US Viral AI Video Studio", page_icon="🎬", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #0b0f19; color: #f8fafc; }
    .stButton>button { 
        background: linear-gradient(135deg, #2563eb, #7c3aed); 
        color: white; border: none; border-radius: 10px; height: 50px; font-weight: bold; width: 100%;
        box-shadow: 0 4px 15px rgba(37, 99, 235, 0.4);
    }
    .metric-card { 
        background: rgba(17, 24, 39, 0.8); border: 1px solid rgba(59, 130, 246, 0.3); 
        padding: 16px; border-radius: 12px; margin-bottom: 12px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🎬 US Viral AI Video Automation Agent (PRO Fix)")
st.caption("Auto Script • Built-in AI Engine • Clear HD Video Rendering • BD-US Viral Matrix • Auto SEO")

# ১. অটো স্ক্রিপ্ট জেনারেটর
def auto_generate_script_and_seo(niche, topic):
    system_prompt = f"""
    Create a highly engaging 3-scene video script for:
    Niche: {niche}
    Topic: {topic}

    Format reply EXACTLY as follows:
    [SCENE_1_IMG] Visual description for scene 1 (vibrant colors, 8k, cinematic)
    [SCENE_1_VOICE] Hook line for scene 1 (under 16 words)
    [SCENE_2_IMG] Visual description for scene 2 (vibrant action shot)
    [SCENE_2_VOICE] Interesting fact body line (under 20 words)
    [SCENE_3_IMG] Visual description for scene 3 (inspiring climax)
    [SCENE_3_VOICE] Call to action line (under 16 words)
    [THUMBNAIL] High CTR thumbnail visual description
    [VIRAL_SCORE] Estimated viral reach (e.g. 96%)
    [EST_CPM] Estimated CPM (e.g. $30.00)
    [EST_RPM] Estimated RPM (e.g. $14.00)
    [US_TIME] Optimal US time (e.g. Monday • 02:00 PM EST)
    [BD_TIME] Optimal Bangladesh time (e.g. মঙ্গলবার • রাত ০১:০০ টা BST)
    [BD_REASON] Why this time works
    [TITLE] Catchy Clickbait Title
    [DESC] SEO Optimized Description
    [TAGS] 10 comma separated tags
    [HASHTAGS] 5 trending hashtags
    """
    try:
        url = f"https://text.pollinations.ai/{urllib.parse.quote(system_prompt)}?model=openai"
        res = requests.get(url, timeout=25)
        if res.status_code == 200 and len(res.text) > 100:
            return res.text
    except Exception:
        pass

    # ফলব্যাক ব্যাকআপ
    return f"""
    [SCENE_1_IMG] Glowing golden vault opening, bright cinematic lighting, 8k
    [SCENE_1_VOICE] What if the secrets of the ultra-wealthy were finally revealed?
    [SCENE_2_IMG] Modern businessman looking at glowing financial holographic data
    [SCENE_2_VOICE] They never keep wealth in cash; they invest in assets that beat inflation.
    [SCENE_3_IMG] Luxury modern mansion with sports cars at sunset, vibrant cinematic
    [SCENE_3_VOICE] Follow now to master the financial rules of the top one percent.
    [THUMBNAIL] Secret wealth strategy revealed, high contrast
    [VIRAL_SCORE] 97%
    [EST_CPM] $32.00
    [EST_RPM] $15.00
    [US_TIME] Monday • 01:30 PM EST
    [BD_TIME] মঙ্গলবার • রাত ১২:৩০ AM (BST)
    [BD_REASON] US অফিস লাঞ্চ আওয়ারে প্রচুর রিটেনশন পাওয়া যায়।
    [TITLE] The 1% Secret to True Financial Freedom
    [DESC] Learn how top investors manage their assets effectively in 2025.
    [TAGS] finance, wealth, investing, money, business
    [HASHTAGS] #Finance #Wealth #Investing #Money #Viral
    """

# ২. ভয়েসওভার ইঞ্জিন
async def auto_create_voice(text, output_file):
    try:
        communicate = edge_tts.Communicate(text, "en-US-ChristopherNeural")
        await communicate.save(output_file)
    except Exception:
        pass

# ৩. নিরাপদ ও উজ্জ্বল ইমেজ জেনারেটর (কখনোই কালো হবে না)
def auto_fetch_visual(prompt, width, height, output_file, scene_idx=0):
    success = False
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    
    try:
        clean_prompt = re.sub(r'[^a-zA-Z0-9\s,]', '', prompt)[:140]
        full_prompt = urllib.parse.quote(f"{clean_prompt}, vibrant colorful lighting, masterpiece, photorealistic, 8k")
        url = f"https://image.pollinations.ai/prompt/{full_prompt}?width={width}&height={height}&nologo=true"
        
        r = requests.get(url, headers=headers, timeout=20)
        if r.status_code == 200 and len(r.content) > 3000:
            with open(output_file, "wb") as f:
                f.write(r.content)
            # নিশ্চিত করুন ছবিটি RGB ফরম্যাটে আছে
            with Image.open(output_file) as im:
                im.convert("RGB").save(output_file, "JPEG", quality=95)
            success = True
    except Exception:
        success = False

    # ইন্টারনেট সমস্যা হলে উজ্জ্বল সিনেমাটিক ব্যাকগ্রাউন্ড তৈরি হবে (কখনো কালো থাকবে না)
    if not success or not os.path.exists(output_file) or os.path.getsize(output_file) < 1000:
        # আকর্ষণীয় উজ্জ্বল রঙ (নীল, বেগুনী, মেরুন ইত্যাদি)
        palettes = [
            (24, 43, 73),   # Royal Blue
            (63, 20, 86),   # Rich Purple
            (15, 76, 92)    # Vibrant Teal
        ]
        bg_color = palettes[scene_idx % len(palettes)]
        img = Image.new("RGB", (width, height), color=bg_color)
        draw = ImageDraw.Draw(img)
        
        # ভিজ্যুয়াল ডিজাইনের জন্য হালকা বর্ডার
        draw.rectangle([(20, 20), (width - 20, height - 20)], outline=(255, 255, 255), width=3)
        img.save(output_file, "JPEG", quality=95)

# সাইডবার
with st.sidebar:
    st.header("⚙️ ভিডিও ফরম্যাট")
    video_ratio = st.selectbox("📐 স্ক্রিন সাইজ:", ["9:16 Vertical (Shorts/Reels/TikTok)", "16:9 Widescreen (YouTube Long)"])
    st.info("💡 ব্রাউজার কমপ্যাটিবিলিটির জন্য H.264 (YUV420P) কালার এনকোডার সক্রিয় করা হয়েছে।")

col_a, col_b = st.columns(2)
with col_a:
    niche = st.selectbox("🎯 Target US High-CPM Niche:", [
        "Personal Finance & Wealth ($25-$50 CPM)",
        "AI, Future Tech & Automation ($18-$35 CPM)",
        "US Real Estate & Luxury Living ($20-$40 CPM)",
        "Health, Longevity & Biohacking ($15-$30 CPM)",
        "True Crime & Deep Mysteries ($12-$22 CPM)",
        "Dark Stoic Psychology & Mindset ($10-$20 CPM)"
    ])
with col_b:
    topic = st.text_input("💡 Video Topic / Script Idea:", placeholder="e.g., The 1% Investment Rule")

if st.button("🚀 তৈরি করুন ফুল এইচডি ভিডিও"):
    if not topic:
        st.warning("দয়া করে একটি বিষয়ের নাম বা আইডিয়া লিখুন!")
    else:
        width, height = (1080, 1920) if "9:16" in video_ratio else (1920, 1080)
        
        # ধাপ ১: স্ক্রিপ্ট তৈরি
        with st.spinner("🧠 ধাপ ১/৩: এআই স্ক্রিপ্ট ও ভাইরাল মেটাডেটা প্রস্তুত হচ্ছে..."):
            raw_content = auto_generate_script_and_seo(niche, topic)

            def get_val(tag):
                m = re.search(rf"\[{tag}\](.*?)(?=\[\w+\]|$)", raw_content, re.DOTALL)
                return m.group(1).strip() if m else ""

            scenes = []
            for i in range(1, 4):
                img_p = get_val(f"SCENE_{i}_IMG") or f"Vibrant cinematic shot of {topic}"
                voice_p = get_val(f"SCENE_{i}_VOICE") or f"The real secret about {topic} revealed."
                scenes.append({"img": img_p, "voice": voice_p})

            thumb_p = get_val("THUMBNAIL") or topic
            viral_score = get_val("VIRAL_SCORE") or "96%"
            cpm_val = get_val("EST_CPM") or "$30.00"
            rpm_val = get_val("EST_RPM") or "$14.00"
            us_time = get_val("US_TIME") or "02:00 PM EST"
            bd_time = get_val("BD_TIME") or "রাত ০১:০০ টা BST"
            bd_reason = get_val("BD_REASON") or "US ট্রাফিক এই সময়ে সবচেয়ে বেশি একটিভ থাকে।"
            title = get_val("TITLE") or topic
            desc = get_val("DESC") or f"Complete guide on {topic}."
            tags = get_val("TAGS") or "finance, viral, success"
            hashtags = get_val("HASHTAGS") or "#Viral #Trending"

        # ধাপ ২: ভিজ্যুয়াল ও ভয়েস তৈরি
        clips = []
        p_bar = st.progress(0)

        for idx, sc in enumerate(scenes):
            st.spinner(f"🎬 ধাপ ২/৩: সিন #{idx+1} এর ভিজ্যুয়াল ও ভয়েস সিঙ্ক করা হচ্ছে...")
            a_file = os.path.abspath(f"audio_{idx}.mp3")
            i_file = os.path.abspath(f"img_{idx}.jpg")

            # ভয়েস তৈরি
            asyncio.run(auto_create_voice(sc["voice"], a_file))
            
            # অডিও ডিউরেশন নেওয়া
            duration = 4.0
            audio_clip = None
            if os.path.exists(a_file) and os.path.getsize(a_file) > 500:
                try:
                    audio_clip = AudioFileClip(a_file)
                    duration = max(audio_clip.duration, 2.5)
                except Exception:
                    audio_clip = None

            # ছবি তৈরি
            auto_fetch_visual(sc["img"], width, height, i_file, idx)
            
            # সরাসরি PIL দিয়ে খুলে RGB NumPy Array তে নেওয়া (কালো স্ক্রিন হওয়া শতভাগ বন্ধ করবে)
            with Image.open(i_file) as pil_im:
                pil_im = pil_im.convert("RGB").resize((width, height))
                img_array = np.array(pil_im)

            clip = ImageClip(img_array)

            # ডিউরেশন ও অডিও যোগ
            if hasattr(clip, "with_duration"):
                clip = clip.with_duration(duration)
                if audio_clip:
                    clip = clip.with_audio(audio_clip)
            else:
                clip = clip.set_duration(duration)
                if audio_clip:
                    clip = clip.set_audio(audio_clip)

            clips.append(clip)
            p_bar.progress((idx + 1) / 4)

        # থাম্বনেইল তৈরি
        thumb_file = os.path.abspath("thumbnail.jpg")
        auto_fetch_visual(f"{thumb_p}, colorful masterpiece", 1280, 720, thumb_file, 1)
        p_bar.progress(1.0)

        # ধাপ ৩: রেন্ডারিং (Pixel Format ফিক্স সহ)
        final_video_name = os.path.abspath("Final_Video.mp4")
        with st.spinner("🎞️ ধাপ ৩/৩: 1080p ফুল এইচডি ভিডিও এনকোডিং ও রেন্ডারিং হচ্ছে..."):
            final_video = concatenate_videoclips(clips, method="compose")
            
            # '-pix_fmt', 'yuv420p' নিশ্চিত করবে ব্রাউজারে ভিডিও যেন কখনোই কালো না দেখায়
            final_video.write_videofile(
                final_video_name,
                fps=24,
                codec="libx264",
                audio_codec="aac",
                ffmpeg_params=["-pix_fmt", "yuv420p"],
                preset="fast"
            )

        st.success("🎉 আপনার ফুল এইচডি ভিডিও সফলভাবে প্রস্তুত হয়েছে!")

        # প্রিভিউ এবং ডাউনলোড
        st.markdown("---")
        c_left, c_right = st.columns([1.5, 1])

        with c_left:
            st.subheader("📺 প্রস্তুতকৃত ভিডিও")
            # বাইনারি রিড করে ভিডিও প্লে করা
            with open(final_video_name, "rb") as vf:
                video_bytes = vf.read()
                st.video(video_bytes, format="video/mp4")
                st.download_button("⬇️ Download Video (MP4)", video_bytes, file_name="Viral_Video.mp4", mime="video/mp4")

        with c_right:
            st.subheader("🖼️ জেনারেটেড থাম্বনেইল")
            st.image(thumb_file, use_column_width=True)
            with open(thumb_file, "rb") as tf:
                st.download_button("⬇️ Download Thumbnail", tf.read(), file_name="Thumbnail.jpg", mime="image/jpeg")

        # US ভাইরাল শিডিউলার মেট্রিক্স
        st.markdown("---")
        st.subheader("📈 US Viral Schedule & Revenue Potential")
        
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("🔥 Viral Potential", viral_score)
        m2.metric("💰 Estimated CPM", cpm_val)
        m3.metric("💵 Estimated RPM", rpm_val)
        m4.metric("🇺🇸 Peak US Slot", us_time)

        st.markdown(f"""
        <div class="metric-card">
            <h4 style="color: #10b981; margin:0 0 6px 0;">🇧🇩 বাংলাদেশ আপলোড শিডিউল (Viral Posting Time):</h4>
            <p style="font-size: 16px; font-weight: bold; color: #ffffff; margin: 0;">{bd_time}</p>
            <p style="font-size: 13px; color: #cbd5e1; margin-top: 5px;">{bd_reason}</p>
        </div>
        """, unsafe_allow_html=True)

        # এসইও কপি-পেস্ট
        st.subheader("📋 Ready-to-Publish SEO Kit")
        with st.expander("📌 Title, Description, Tags ও Hashtags কপি করুন", expanded=True):
            st.text_input("Title:", title)
            st.text_area("Description:", desc, height=120)
            st.text_input("Tags:", tags)
            st.text_input("Hashtags:", hashtags)
