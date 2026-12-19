import os
import feedparser
import google.generativeai as genai
import requests

# ১. Gemini AI সেটআপ
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-flash')

# ২. RSS ফিড থেকে সংবাদ সংগ্রহ
RSS_URL = "https://rss.app/feeds/_bcRh7QQACws88Q6z.xml"
feed = feedparser.parse(RSS_URL)

if feed.entries:
    latest_news = feed.entries[0]
    original_title = latest_news.title
    original_summary = latest_news.get('summary', original_title)
    news_link = latest_news.link

    # ৩. আন্তর্জাতিক সংবাদপত্রের মান বজায় রেখে AI প্রম্পট
    prompt = f"""
    তুমি একজন আন্তর্জাতিক মানের বস্তুনিষ্ঠ সংবাদ সম্পাদক। নিচের সংবাদটির মূল তথ্য ঠিক রেখে বাংলা ভাষায় সম্পূর্ণ নতুন ও মৌলিক সংবাদ তৈরি করো।

    শর্তাবলী:
    ১. লেখার ভঙ্গি পেশাদার ও নিরপেক্ষ হতে হবে।
    ২. মূল সংবাদের সাথে কোনো বাক্য মিলবে না (১০০% কপিরাইট ফ্রি)।
    ৩. সংবাদের গঠন:
       - নতুন আকর্ষণীয় শিরোনাম
       - ৩ প্যারাগ্রাফে বিস্তারিত বিবরণ
       - ৪-৫টি ট্রেন্ডিং হ্যাশট্যাগ

    সংবাদ তথ্য:
    শিরোনাম: {original_title}
    বিস্তারিত: {original_summary}
    """

    try:
        # AI দিয়ে নতুন নিবন্ধ তৈরি
        response = model.generate_content(prompt)
        rewritten_content = response.text

        # ৪. শুধুমাত্র ফেসবুক পেজে পোস্ট (ব্যক্তিগত প্রোফাইল নিরাপদ রাখতে)
        fb_page_id = os.environ.get("FB_PAGE_ID")
        fb_token = os.environ.get("FB_ACCESS_TOKEN")
        
        if fb_page_id and fb_token:
            fb_caption = f"{rewritten_content}\n\n📌 বিস্তারিত ও মূল খবর দেখতে ক্লিক করুন: {news_link}"
            post_url = f"https://graph.facebook.com/v19.0/{fb_page_id}/feed"
            payload = {
                'message': fb_caption,
                'access_token': fb_token
            }
            res = requests.post(post_url, data=payload)
            if res.status_code == 200:
                print("সংবাদটি নিরাপদভাবে ফেসবুক পেজে পোস্ট হয়েছে!")

        # ৫. ব্লগে Yahoo Style কার্ড সহ পোস্ট
        blogger_id = os.environ.get("BLOGGER_BLOG_ID")
        blogger_token = os.environ.get("BLOGGER_ACCESS_TOKEN")

        if blogger_id and blogger_token:
            # HTML Layout for Yahoo Style Display
            html_content = f"""
            <div style="position: relative; width: 100%; max-width: 650px; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 12px rgba(0,0,0,0.15); font-family: sans-serif;">
                <div style="padding: 20px; line-height: 1.6; font-size: 16px;">
                    {rewritten_content.replace('\n', '<br>')}
                </div>
                <div style="margin-top: 15px; padding: 15px; background: #f4f4f4; text-align: center;">
                    <a href="{news_link}" target="_blank" style="display: inline-block; padding: 10px 20px; background: #6001d2; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold;">
                        📸 ছবির ওপর ক্লিক করে আসল সংবাদ ও সোশ্যাল মিডিয়া পোস্ট দেখুন
                    </a>
                </div>
            </div>
            """

            blog_url = f"https://www.googleapis.com/blogger/v3/blogs/{blogger_id}/posts/"
            headers = {
                'Authorization': f'Bearer {blogger_token}',
                'Content-Type': 'application/json'
            }
            blog_data = {
                "kind": "blogger#post",
                "title": original_title,
                "content": html_content
            }
            blog_response = requests.post(blog_url, headers=headers, json=blog_data, timeout=30)
            blog_response.raise_for_status()
            print("ব্লগে Yahoo স্টাইলে পোস্ট সফল হয়েছে!")

    except Exception as e:
        print("এরর ধরা পড়েছে:", str(e))
