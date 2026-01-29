import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

#stage1
def scrape_hn(p_num):
    url = f"https://news.ycombinator.com/?p={p_num}"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    posts = soup.find_all("tr", class_="athing")
    results = []

    for post in posts:
        #title
        title_tag = post.find("span", class_="titleline")
        title = title_tag.a.text if title_tag else "No title"

        #points and comments
        sub = post.find_next_sibling("tr").find("td", class_="subtext")

        if sub:
            s_tag = sub.find("span", class_='score')
            points = int(s_tag.text.split()[0]) if s_tag else 0

            c_tag = [a for a in sub.find_all("a") if "comment" in a.text]
            comments = int(c_tag[0].text.split()[0]) if c_tag else 0
        else:
            points, comments = 0, 0

        results.append({
            "title": title,
            "points": points,
            "comments": comments
        })

    return results

all_posts = []

for page in range(1,6):
    posts = scrape_hn(page)
    all_posts.extend(posts)

for i, post in enumerate(all_posts, start=1):
    print(f"{i}.{post['title']} | Points: {post['points']} | Comments: {post['comments']}")

def analyze(all_posts):
    total_points = 0
    total_comments = 0
    more_likes_posts = []
    more_comments_posts = []
    ai_posts = []

    for post in all_posts:
        #total
        total_points += post['points']
        total_comments += post['comments']

        #ai
        if "AI" in post["title"].upper().split():
            ai_posts.append(post)

        #like/comment
        if post['points'] > post['comments']:
            more_likes_posts.append(post)
        elif post['points'] < post["comments"]:
            more_comments_posts.append(post)

        #score
        post['score'] = post['points'] / (post['comments'] + 2)

    n = len(all_posts)
    mid_points = total_points / n
    mid_comments = total_comments / n

    top5 = sorted(all_posts, key=lambda p:p['points'], reverse=True)[:5]
    most_talked = max(all_posts, key=lambda p: p['comments'])
    most_scored = max(all_posts, key=lambda p: p['points'])
    most_interesting = max(all_posts, key=lambda p: p['score'])

    print("\nTop5 Posts\n")
    for post in top5:
        print(f"{post['title']} -- Points:{post['points']}")

    print("\nAI posts\n")
    for post in ai_posts:
        print(f"- {post['title']}")

    print("\nMiddle points and comments\n")
    print(f"Points-{mid_points:.2f}")
    print(f"Comments-{mid_comments:.2f}")
    print(f"Most Points: {most_scored['title']} | Points:{most_scored['points']}")
    print(f"Most Talked: {most_talked['title']} | Comments:{most_talked['comments']}")

    if len(more_likes_posts) > len(more_comments_posts):
        print('This list has more likes than comments')
    elif len(more_likes_posts) < len(more_comments_posts):
        print('This list has more comments than likes')
    else:
        print('Likes and comments are equal')

    print("\nMost Interesting Post\n")
    print(f"Most Interesting: {most_interesting['title']} | Score:{most_interesting['score']:.2f}")

    return all_posts

analyze(all_posts)


#stage5
first_posts = all_posts[:10]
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
print("Analysis graph saved as 'hacker_news_analysis.png'")
#


