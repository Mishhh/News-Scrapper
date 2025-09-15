# Indian Express Business News Scraper

This application scrapes **Business section articles** from [Indian Express](https://indianexpress.com/) and stores them in a **SQLite database** (`articles.db`).  

The application is containerized using **Docker** and can be run easily with **Docker Compose**.


---


## 🚀 Features
- Scrapes latest **Business news articles** from Indian Express.
- Extracts:
  - Title
  - Author
  - Publication date
  - Article content
  - URL
- Saves data into **SQLite (`articles.db`)**.
- Uses **requests + BeautifulSoup** for scraping.


---


## 📂 Project Structure
``` tree
News-Scraper/
│── scrape_articles.py # Main scraper script
│── requirements.txt # Python dependencies
│── Dockerfile # Container build instructions
│── docker-compose.yaml # Compose file for running the app
│── README.md # Documentation
```

---

## 🛠️ Setup Instructions

### 1. Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed  
- [Docker Compose](https://docs.docker.com/compose/) (already included with Docker Desktop on Windows/Mac)

Verify installation:
```bash
docker --version
docker compose version
```


### 2. Build and Run with Docker Compose

 - From inside the Task-2 folder, run:

``` bash
docker compose up --build
```

- This will:
  - Build the Docker image
  - Run the scraper
  - Save results into articles.db in the same folder

### 3. Stopping the Application

 - Press CTRL + C to stop the container.
 - Or run:
   
``` bash
docker compose down
```
### 4. Accessing the Database

 - The scraper creates a file called articles.db in the Task-2 folder.
 - You can explore it using:
``` bash
sqlite3 articles.db
```
- Example query :
``` bash
  SELECT title, publication_date FROM articles LIMIT 5;
```

### 5. Sample Output
 - After running the scraper, the `articles.db` file will contain rows like:
```

| id | title                                | author     | publication_date     | url                          |
|----|--------------------------------------|------------|----------------------|------------------------------|
| 1  | RBI announces new monetary policy    | Staff      | 2025-09-11 09:30:00 | https://indianexpress.com/...|
| 2  | Markets rally after policy changes   | Reporter X | 2025-09-11 12:45:00 | https://indianexpress.com/...|
```

---

### 🧰 Tech Stack 

  - Python 3.11
  - Requests
  - BeautifulSoup4
  - SQLite
  - Docker / Docker Compose

---

## 👩‍💻 Author
Mishalee Lambat


