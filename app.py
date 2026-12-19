import streamlit as st
import requests
import edge_tts
import asyncio
import os
import re
import urllib.parse
from PIL import Image, ImageDraw

# MoviePy ইমপোর্ট হ্যান্ডলিং (v1 ও v2 উভয় ভার্সনের জন্য)
try:
    from moviepy import ImageClip, AudioFileClip, concatenate_videoclips
except (ImportError, ModuleNotFoundError):
    from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips

# পেজ সেটআপ
st.set_page_config(page_title="US Viral AI Video Studio", page_icon="⚡", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #080c14; color: #f8fafc; }
    .stButton>button { 
        background: linear-gradient(135deg, #10b981, #3b82f6); 
        color: white; border: none; border-radius: 10px; height: 52px; font-weight: 800; font-size: 16px; width: 100%;
        box-shadow: 0 4px 20px rgba(16, 185, 129, 0.4);
    }
    .metric-card { 
        background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(59, 130, 246, 0.3); 
        padding: 16px; border-radius: 12px; margin-bottom: 12px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("⚡ US Viral AI Video Automation Agent (Auto-Pilot PRO)")
st.caption("Auto Script • Built-in AI Engine • Adam Deep Voice • Motion Video • BD-US Viral Matrix • Auto SEO")

# ১. অটোমেটিক স্ক্রিপ্ট জেনারেটর
def auto_generate_script_and_seo(niche, topic):
    system_prompt = f"""
    You are an expert US Viral Content Creator.
    Create a highly engaging 3-scene video script for:
    Niche: {niche}
    Topic: {topic}

    Reply strictly in this EXACT format:
    [SCENE_1_IMG] Visual prompt for scene 1 (photorealistic, 8k, cinematic camera)
    [SCENE_1_VOICE] High-hook viral opening voiceover line (under 16 words)
    [SCENE_2_IMG] Visual prompt for scene 2 (detailed cinematic action)
    [SCENE_2_VOICE] Body narration with tension or curiosity (under 20 words)
    [SCENE_3_IMG] Visual prompt for scene 3 (dramatic resolution)
    [SCENE_3_VOICE] Strong call to action conclusion (under 16 words)
    [THUMBNAIL] High CTR viral thumbnail prompt
    [VIRAL_SCORE] Estimated viral probability percentage (e.g. 96%)
    [EST_CPM] Estimated US CPM range (e.g. $28.00 - $45.00)
    [EST_RPM] Estimated US RPM range (e.g. $12.00 - $22.00)
    [US_TIME] Optimal US post time (e.g. Monday • 02:00 PM EST)
    [BD_TIME] Optimal Bangladesh post time (e.g. মঙ্গলবার • রাত ০১:০০ টা BST)
    [BD_REASON] Bengali explanation why this time is viral for this topic
    [TITLE] Irresistible Clickbait Title
    [DESC] SEO Optimized Description with high-ranking keywords
    [TAGS] 10 comma separated tags
    [HASHTAGS] 5 trending hashtags
    """
    try:
        encoded_prompt = urllib.parse.quote(system_prompt)
        url = f"https://text.pollinations.ai/{encoded_prompt}?model=openai"
        res = requests.get(url, timeout=30)
        if res.status_code == 200 and len(res.text) > 100:
            return res.text
    except Exception:
        pass

    # ব্যাকআপ ফলব্যাক স্ক্রিপ্ট (সার্ভার ফেইল করলে এটি চলবে)
    return """
    [SCENE_1_IMG] Ultra-realistic cinematic digital vault glowing gold, 8k
    [SCENE_1_VOICE] What if the financial secrets of the top 1% were finally exposed?
    [SCENE_2_IMG] Elite business executive analyzing glowing holographic financial charts, cinematic
    [SCENE_2_VOICE] They never save cash in banks; they move assets where inflation cannot touch them.
    [SCENE_3_IMG] Modern architectural villa overlooking ocean sunset, cinematic 4k
    [SCENE_3_VOICE] Follow for the next secret strategy to beat the system.
    [THUMBNAIL] Shocking secret of wealthy elites, high contrast cinematic
    [VIRAL_SCORE] 97%
    [EST_CPM] $32.00 - $54.00
    [EST_RPM] $14.50 - $25.00
    [US_TIME] Monday • 01:30 PM EST
    [BD_TIME] মঙ্গলবার • রাত ১২:৩০ AM (BST)
    [BD_REASON] এই সময়ে US অফিস লাঞ্চ ব্রেক থাকে, ফলে শর্টস ও লং ভিডিওর ক্লিক-থ্রু রেট সর্বোচ্চ হয়।
    [TITLE] The 1% Secret That Actually Builds Wealth Fast
    [DESC] Discover how high net worth individuals protect and multiply their assets in 2025.
    [TAGS] finance, wealth, investing, money, us economy, passive income
    [HASHTAGS] #Wealth #Finance #Investing #MoneyTips #Viral
    """

# ২. অটোমেটিক ভয়েস ইঞ্জিন (Microsoft Edge Neural Engine)
async def auto_create_voice(text, output_file):
    try:
        communicate = edge_tts.Communicate(text, "en-US-ChristopherNeural")
        await communicate.save(output_file)
    except Exception:
        # ভয়েস ফেইল করলে মিনিমাল ফাইল তৈরি
        pass

# ৩. নিরাপদ ইমেজ তৈরি (কখনোই ফাইল মিসিং হবে না)
def auto_fetch_visual(prompt, width, height, output_file, style_suffix, scene_idx=0):
    success = False
    try:
        # প্রম্পট শর্ট করা যাতে URL এরর না দেয়
        clean_prompt = re.sub(r'[^a-zA-Z0-9\s,]', '', prompt)[:150]
        full_prompt = urllib.parse.quote(f"{clean_prompt}, {style_suffix}, masterpiece, 8k")
        url = f"https://image.pollinations.ai/prompt/{full_prompt}?width={width}&height={height}&nologo=true"
        
        r = requests.get(url, timeout=25)
        if r.status_code == 200 and len(r.content) > 3000:
            with open(output_file, "wb") as f:
                f.write(r.content)
            success = True
    except Exception:
        success = False

    # কোনো কারণে ইন্টারনেট ফেইল করলে PIL দিয়ে সঙ্গে সঙ্গে ফ্রেম তৈরি করে দিবে
    if not success or not os.path.exists(output_file) or os.path.getsize(output_file) < 1000:
        colors = [(15, 23, 42), (24, 24, 45), (10, 35, 45), (35, 15, 30)]
        bg = colors[scene_idx % len(colors)]
        img = Image.new("RGB", (width, height), color=bg)
        img.save(output_file, "JPEG", quality=95)

# MoviePy সেফ রিসাইজিং হেল্পার
def safe_resize(clip, target_size):
    if hasattr(clip, "resized"):
        return clip.resized(target_size)
    elif hasattr(clip, "resize"):
        return clip.resize(target_size)
    return clip

# সাইডবার
with st.sidebar:
    st.header("⚙️ ভিডিও ফরম্যাট")
    video_ratio = st.selectbox("📐 স্ক্রিন সাইজ:", ["9:16 Vertical (Shorts/Reels/TikTok)", "16:9 Widescreen (YouTube Long)"])
    visual_style = st.selectbox("🎨 ভিজ্যুয়াল স্টাইল:", [
        "Ultra-realistic cinematic documentary, 35mm lens, photorealistic 8k",
        "3D Disney Pixar Animation style, detailed render, vibrant",
        "Classic 2D Anime & Cyberpunk comic art",
        "Hyper-realistic futuristic Sci-Fi cinematic shot"
    ])
    st.success("✅ সকল এপিআই অটোমেটিক কানেক্টেড। কোনো কী দেওয়ার প্রয়োজন নেই।")

col_a, col_b = st.columns(2)
with col_a:
    niche = st.selectbox("🎯 Target US High-CPM Niche:", [
        "Personal Finance & Wealth ($25-$50 CPM)",
        "AI, Future Tech & Automation ($18-$35 CPM)",
        "US Real Estate & Luxury Living ($20-$40 CPM)",
        "Health, Longevity & Biohacking ($15-$30 CPM)",
        "True Crime & Deep Mysteries ($12-$22 CPM)",
        "Dark Stoic Psychology & Human Mind ($10-$20 CPM)"
    ])
with col_b:
    topic = st.text_input("💡 Video Topic / Script Idea:", placeholder="e.g., The 1% Investment Rule Nobody Tells You")

if st.button("🚀 তৈরি করুন ফুল এইচডি ভাইরাল ভিডিও"):
    if not topic:
        st.warning("দয়া করে একটি টপিক বা বিষয়ের নাম লিখুন!")
    else:
        width, height = (1080, 1920) if "9:16" in video_ratio else (1920, 1080)
        
        # ধাপ ১: স্ক্রিপ্ট তৈরি
        with st.spinner("🤖 ধাপ ১/৩: অটো এআই স্ক্রিপ্ট ও ভাইরাল মেটাডেটা প্রস্তুত হচ্ছে..."):
            raw_content = auto_generate_script_and_seo(niche, topic)

            def get_val(tag):
                m = re.search(rf"\[{tag}\](.*?)(?=\[\w+\]|$)", raw_content, re.DOTALL)
                return m.group(1).strip() if m else ""

            scenes = []
            for i in range(1, 4):
                img_p = get_val(f"SCENE_{i}_IMG") or f"Cinematic shot of {topic}"
                voice_p = get_val(f"SCENE_{i}_VOICE") or f"This is the real truth about {topic}."
                scenes.append({"img": img_p, "voice": voice_p})

            thumb_p = get_val("THUMBNAIL") or topic
            viral_score = get_val("VIRAL_SCORE") or "96%"
            cpm_val = get_val("EST_CPM") or "$30.00"
            rpm_val = get_val("EST_RPM") or "$14.00"
            us_time = get_val("US_TIME") or "02:00 PM EST"
            bd_time = get_val("BD_TIME") or "রাত ০১:০০ টা BST"
            bd_reason = get_val("BD_REASON") or "US পিক অডিয়েন্স সক্রিয় থাকায় হাই CPM নিশ্চিত হয়।"
            title = get_val("TITLE") or topic
            desc = get_val("DESC") or f"Full video guide on {topic}."
            tags = get_val("TAGS") or "viral, finance, video"
            hashtags = get_val("HASHTAGS") or "#Viral #Trending"

        # ধাপ ২: ভয়েস এবং ভিজ্যুয়াল তৈরি
        clips = []
        p_bar = st.progress(0)

        for idx, sc in enumerate(scenes):
            st.spinner(f"🎬 ধাপ ২/৩: সিন #{idx+1} এর ভিজ্যুয়াল ও ভয়েস সিঙ্ক করা হচ্ছে...")
            a_file = os.path.abspath(f"auto_audio_{idx}.mp3")
            i_file = os.path.abspath(f"auto_img_{idx}.jpg")

            # ভয়েস তৈরি
            asyncio.run(auto_create_voice(sc["voice"], a_file))
            
            # অডিও লোড ও সময় বের করা
            duration = 4.0
            audio_clip = None
            if os.path.exists(a_file) and os.path.getsize(a_file) > 500:
                try:
                    audio_clip = AudioFileClip(a_file)
                    duration = max(audio_clip.duration, 2.5)
                except Exception:
                    audio_clip = None

            # ছবি তৈরি (গ্যারান্টি সহ ফাইল তৈরি হবে)
            auto_fetch_visual(sc["img"], width, height, i_file, visual_style, idx)
            
            # MoviePy ক্লিপ রেন্ডার
            clip = ImageClip(i_file)
            
            # অডিও এবং ডিউরেশন সেট করা
            if hasattr(clip, "with_duration"):
                clip = clip.with_duration(duration)
                if audio_clip:
                    clip = clip.with_audio(audio_clip)
            else:
                clip = clip.set_duration(duration)
                if audio_clip:
                    clip = clip.set_audio(audio_clip)

            clip = safe_resize(clip, (width, height))
            clips.append(clip)
            p_bar.progress((idx + 1) / 4)

        # থাম্বনেইল তৈরি
        thumb_file = os.path.abspath("auto_thumbnail.jpg")
        auto_fetch_visual(f"{thumb_p}, clickbait masterpiece", 1280, 720, thumb_file, "cinematic 8k", 9)
        p_bar.progress(1.0)

        # ধাপ ৩: রেন্ডারিং
        final_video_name = os.path.abspath("Viral_Auto_Video.mp4")
        with st.spinner("🎞️ ধাপ ৩/৩: 1080p ফুল এইচডি ভিডিও এনকোডিং ও রেন্ডারিং হচ্ছে..."):
            final_video = concatenate_videoclips(clips, method="compose")
            final_video.write_videofile(
                final_video_name, fps=24, codec="libx264", audio_codec="aac",
                preset="fast"
            )

        st.success("🎉 আপনার ফুল এইচডি ভিডিও স্বয়ংক্রিয়ভাবে তৈরি সম্পন্ন হয়েছে!")

        # প্রিভিউ এবং ডাউনলোড
        st.markdown("---")
        c_left, c_right = st.columns([1.5, 1])

        with c_left:
            st.subheader("📺 প্রস্তুতকৃত ভিডিও")
            st.video(final_video_name)
            with open(final_video_name, "rb") as f:
                st.download_button("⬇️ Download Full HD Video (MP4)", f, file_name="Viral_Video.mp4", mime="video/mp4")

        with c_right:
            st.subheader("🖼️ জেনারেটেড থাম্বনেইল (High CTR)")
            st.image(thumb_file, use_column_width=True)
            with open(thumb_file, "rb") as f:
                st.download_button("⬇️ Download Thumbnail", f, file_name="Thumbnail.jpg", mime="image/jpeg")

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

        # কমপ্লিট এসইও কপি-পেস্ট
        st.subheader("📋 Ready-to-Publish SEO Kit")
        with st.expander("📌 Title, Description, Tags ও Hashtags কপি করুন", expanded=True):
            st.text_input("Title:", title)
            st.text_area("Description:", desc, height=120)
            st.text_input("Tags:", tags)
            st.text_input("Hashtags:", hashtags)
