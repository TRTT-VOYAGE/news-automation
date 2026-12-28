import os

from publishing_safety import publication_is_approved, render_blogger_content, validate_source_url


def main() -> int:
    # Fail closed before importing provider SDKs or making any network request.
    if not publication_is_approved(os.environ.get("PUBLISH_APPROVED")):
        print("Publishing disabled: PUBLISH_APPROVED must be set to 'true' after Owner approval.")
        return 0

    import feedparser
    import google.generativeai as genai
    import requests

    # ১. Gemini AI সেটআপ
    genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
    model = genai.GenerativeModel("gemini-flash")

    # ২. RSS ফিড থেকে সংবাদ সংগ্রহ
    rss_url = "https://rss.app/feeds/_bcRh7QQACws88Q6z.xml"
    feed = feedparser.parse(rss_url)

    if not feed.entries:
        print("কোনো RSS সংবাদ পাওয়া যায়নি।")
        return 0

    latest_news = feed.entries[0]
    original_title = latest_news.title
    original_summary = latest_news.get("summary", original_title)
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
        news_link = validate_source_url(news_link)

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
                "message": fb_caption,
                "access_token": fb_token,
            }
            res = requests.post(post_url, data=payload)
            if res.status_code == 200:
                print("সংবাদটি নিরাপদভাবে ফেসবুক পেজে পোস্ট হয়েছে!")

        # ৫. ব্লগে Yahoo Style কার্ড সহ পোস্ট
        blogger_id = os.environ.get("BLOGGER_BLOG_ID")
        blogger_token = os.environ.get("BLOGGER_ACCESS_TOKEN")

        if blogger_id and blogger_token:
            html_content = render_blogger_content(rewritten_content, news_link)
            blog_url = f"https://www.googleapis.com/blogger/v3/blogs/{blogger_id}/posts/"
            headers = {
                "Authorization": f"Bearer {blogger_token}",
                "Content-Type": "application/json",
            }
            blog_data = {
                "kind": "blogger#post",
                "title": original_title,
                "content": html_content,
            }
            blog_response = requests.post(blog_url, headers=headers, json=blog_data, timeout=30)
            blog_response.raise_for_status()
            print("ব্লগে Yahoo স্টাইলে পোস্ট সফল হয়েছে!")

    except Exception as exc:
        print("এরর ধরা পড়েছে:", str(exc))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
