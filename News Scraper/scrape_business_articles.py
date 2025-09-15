import requests
from bs4 import BeautifulSoup
import sqlite3
from datetime import datetime



# Creating SQLite DB & schema

def create_db(db_name="articles.db"):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_date TEXT,
            content TEXT NOT NULL,
            url TEXT UNIQUE
        )
    """)
    conn.commit()
    conn.close()


# Saving article to database

def save_article(title, author, pub_date, content, url, db_name="articles.db"):
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT OR IGNORE INTO articles (title, author, publication_date, content, url)
            VALUES (?, ?, ?, ?, ?)
        """, (title, author, pub_date, content, url))
        conn.commit()
        conn.close()
    except sqlite3.Error as e:
        print(f"Database error: {e}")



# Scraping Indian Express BUSINESS articles

def scrape_indian_express():
    url = "https://indianexpress.com/"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Request failed: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    # Dinding all links with '/business/' in URL
    links = [a["href"] for a in soup.find_all("a", href=True) if "/business/" in a["href"]]

    # Removing duplicates
    links = list(set(links))  
    print(f"Found {len(links)} business article links.")

    for link in links: 
        try:
            article_resp = requests.get(link, timeout=10)
            article_resp.raise_for_status()
            article_soup = BeautifulSoup(article_resp.text, "html.parser")

            # Extract title
            title = article_soup.find("h1")
            title = title.get_text(strip=True) if title else "No Title"

            # Extract author 
            author_tag = article_soup.find("a", class_="bulletProj")
            author = author_tag.get_text(strip=True) if author_tag else None

            # Extract publication date 
            date_tag = article_soup.find("span", attrs={"itemprop": "dateModified"})
            pub_date = date_tag.get("content") if date_tag else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Extract content
            paragraphs = article_soup.find_all("p")
            content = " ".join([p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)])
            if not content:
                continue  

            # Save to DB
            save_article(title, author, pub_date, content, link)

            # print(f"Saved: {title[:60]}... | Author: {author} | Date: {pub_date}")

        except Exception as e:
            print(f"Skipping {link} due to error: {e}")




if __name__ == "__main__":
    create_db()
    scrape_indian_express()
    print("Scraping completed and data stored in SQLite database (articles.db).")
