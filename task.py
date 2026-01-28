import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

#stage1
def get_posts_from_page(page_number):
    url = f"https://news.ycombinator.com/?p={page_number}"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    posts = soup.find_all("tr", class_="athing")
    page_data = []

    for post in posts:
        #title
        title_tag = post.find("span", class_="titleline")
        if title_tag:
            title = title_tag.a.text
        else:
            title = "No title"

        #points and comments
        subtext = post.find_next_sibling("tr").find("td", class_="subtext")
        points = 0
        comments = 0

        if subtext:
            #points
            score = subtext.find("span", class_="score")
            if score:
                points = int(score.text.split()[0])

            #comments
            links = subtext.find_all("a")
            if links:
                last_link = links[-1].text
                if "comment" in last_link:
                    comments = int(last_link.split()[0])

        page_data.append({
            "title": title,
            "points": points,
            "comments": comments
        })

    return page_data

all_posts = []

for page in range(1,6):
    posts = get_posts_from_page(page)
    all_posts.extend(posts)

for i, post in enumerate(all_posts, start=1):
    print(f"{i}. {post['title']} | Points: {post['points']} | Comments: {post['comments']}")

print("\n")
#stage2
top_5_points = sorted(all_posts, key=lambda x: x["points"],reverse=True)[:5]
print("Top 5 posts with the most points")

for post in top_5_points:
    print(f"{post['title']} | Points: {post['points']} | Comments: {post['comments']}")

print("\n")
ai_posts = []

for post in all_posts:
    if "AI" in post['title']:
        ai_posts.append(post)

print("Posts with AI in the title")
for post in ai_posts:
    print(f"{post['title']} | Points: {post['points']} | Comments: {post['comments']}")

#stage3
#avarage points
print("\n")
total_points = 0
for post in all_posts:
    total_points = total_points + post['points']

average_points = total_points / len(all_posts)

print(f"Orta points: {average_points:.2f}")

#average comments
total_comments = 0
for post in all_posts:
    total_comments = total_comments + post['comments']

average_comments = total_comments / len(all_posts)

print(f"Orta comments: {average_comments:.2f}\n")

#posts with few comments and many likes
like_heavy = []
for post in all_posts:
    if post['points'] > post['comments']:
        like_heavy.append(post)

#posts with many comments and few likes
comment_heavy = []
for post in all_posts:
    if post['points'] < post['comments']:
        comment_heavy.append(post)

print(f"Posts with few comments and many likes: {len(like_heavy)}")
print(f"Posts with many comments and few likes: {len(comment_heavy)}\n")

#comments and likes(with percentage)
like_heavy_ratio = len(like_heavy) / len(all_posts) * 100
comment_heavy_ratio = len(comment_heavy) / len(all_posts) * 100

print(f"Posts with few comments and many likes(with percentage): {like_heavy_ratio:.2f}%")
print(f"Posts with many comments and few likes(with percentage): {comment_heavy_ratio:.2f}%\n")

#posts with the most comments and points
most_comments = max(all_posts, key=lambda x: x["comments"])
most_points = max(all_posts, key=lambda x: x["points"])

print(f"Most comments: {most_comments['title']} | {most_comments['comments']}")
print(f"Most points: {most_points['title']} | {most_points['points']}\n")


#stage4
for post in all_posts:
    if post["comments"] > 0:
        post["score"] = post["points"] / post["comments"]
    else:
        post["score"] = post["points"]

most_interesting = max(all_posts, key=lambda x: x["score"])

print("Most interesting post:")
print("Title:", most_interesting["title"])
print("Score:", most_interesting["score"])

least_interesting = min(all_posts, key=lambda x: x["score"])

print("Least interesting post:")
print("Title:", least_interesting["title"])
print("Score:", least_interesting["score"])


#stage5
first_posts = all_posts[:10]

#shorten title
titles = [post['title'][:30] + "..." if len(post['title']) > 50 else post['title'] for post in first_posts]

scores = [post['score'] for post in first_posts]

plt.figure(figsize=(10,5))
plt.bar(titles, scores, color='blue')
plt.title("First 10 Hacker News Posts by Score (Points/Comments Ratio)")
plt.xlabel("Post Titles")
plt.ylabel("Score (Points / Comments)")
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('hacker_news_analysis.png')
plt.close()
print("--- Analysis graph saved as 'hacker_news_analysis.png' ---")
