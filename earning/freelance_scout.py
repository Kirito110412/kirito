import requests
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET
from models.model_router import ModelRouter

class FreelanceScout:
    """Upwork RSS proposal letter writer."""
    def __init__(self):
        self.router = ModelRouter()

    def generate_proposal(self, job_description: str, profile_summary: str) -> str:
        prompt = f"""
        Write a professional, compelling, and concise Upwork proposal for the following job description.

        Job Description:
        {job_description}

        My Profile:
        {profile_summary}

        Proposal:
        """
        return self.router.generate(prompt, force_model="local")

    def fetch_rss_jobs(self, rss_url: str):
        try:
            response = requests.get(rss_url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'xml')
            items = soup.find_all('item')
            jobs = []
            for item in items:
                title_elem = item.find('title')
                desc_elem = item.find('description')
                link_elem = item.find('link')

                title = title_elem.text if title_elem else "No Title"
                description = desc_elem.text if desc_elem else "No Description"
                link = link_elem.text if link_elem else "No Link"

                jobs.append({
                    "title": title,
                    "description": description,
                    "link": link
                })
            return jobs
        except Exception as e:
            print(f"Error fetching RSS feed: {e}")
            return []
