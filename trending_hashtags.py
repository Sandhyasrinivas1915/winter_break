import re
from collections import Counter

posts = []
last_time = 0

while True:
    time = int(input("\nEnter time in minutes (-1 to stop): "))

    if time == -1:
        break

    if time < last_time:
        print("Invalid timestamp")
        continue

    last_time = time
    post = input("Enter post: ")

    
    hashtags = re.findall(r"#\w+", post.lower())

    for tag in hashtags:
        posts.append((time, tag))

    posts = [(t, h) for t, h in posts if time - t < 60]

    count = Counter(h for t, h in posts)

    print("Top 5 trending hashtags:")

    for tag, n in count.most_common(5):
        print(tag, ":", n)
