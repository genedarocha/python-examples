import os
import sys
from typing import List, Dict

# Allow running examples directly
CURRENT_DIR = os.path.dirname(__file__)
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, os.pardir))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from utils.web import fetch_text_from_url  # noqa: E402
from utils.llm import generate_response  # noqa: E402


COMPLEX_TASKS: List[Dict[str, str]] = [
    {"name": "Article Summary", "url": "https://www.iana.org/domains/reserved", "prompt": "Summarize the key purpose of reserved domains for laypeople."},
    {"name": "Python Tutorial TL;DR", "url": "https://docs.python.org/3/tutorial/index.html", "prompt": "Provide a concise TL;DR of this Python tutorial for developers switching from JS."},
    {"name": "News Headline Analysis", "url": "https://www.bbc.com/news", "prompt": "Extract 5 top themes and their sentiment from the front page."},
    {"name": "MDN Guide Digest", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript", "prompt": "Summarize important JS concepts and gotchas from this page for interview prep."},
    {"name": "HN Summary", "url": "https://news.ycombinator.com/", "prompt": "Provide a 5-bullet executive brief of trending topics today."},
    {"name": "Wikipedia Topic Overview", "url": "https://en.wikipedia.org/wiki/Python_(programming_language)", "prompt": "Explain Python's history and strengths in 8 bullets."},
    {"name": "TechCrunch Angle", "url": "https://techcrunch.com/", "prompt": "Identify 3 emerging startup themes and why they matter."},
    {"name": "Ars Technica Highlights", "url": "https://arstechnica.com/", "prompt": "List 5 notable tech stories and provide one-line takeaways."},
    {"name": "Financial Times Themes", "url": "https://www.ft.com/", "prompt": "Extract 3 macroeconomic themes and explain implications."},
    {"name": "NPR Health Check", "url": "https://www.npr.org/sections/health/", "prompt": "Summarize key public health stories with practical advice."},
    {"name": "Reddit Programming Digest", "url": "https://www.reddit.com/r/programming/", "prompt": "Summarize top discussions and common opinions; note controversies."},
    {"name": "KDnuggets Trends", "url": "https://www.kdnuggets.com/", "prompt": "Identify data science trends and practical takeaways."},
    {"name": "Stack Overflow Insights", "url": "https://stackoverflow.blog/", "prompt": "Summarize insights relevant to engineering productivity."},
    {"name": "OpenAI Changelog Digest", "url": "https://openai.com/blog", "prompt": "Summarize latest platform updates and developer impact."},
    {"name": "AWS News Wrap", "url": "https://aws.amazon.com/new/", "prompt": "Summarize notable AWS launches; map to use-cases."},
    {"name": "Azure Updates Wrap", "url": "https://azure.microsoft.com/en-us/updates/", "prompt": "Summarize notable Azure updates; compare to AWS if relevant."},
    {"name": "GCP Release Notes", "url": "https://cloud.google.com/release-notes", "prompt": "List impactful GCP updates; explain how teams can adopt them."},
    {"name": "Wikipedia Cybersecurity", "url": "https://en.wikipedia.org/wiki/Cyber_security", "prompt": "Summarize key concepts for a non-technical executive."},
    {"name": "NIST Cyber Framework", "url": "https://www.nist.gov/cyberframework", "prompt": "Provide a cheat-sheet of the NIST CSF functions with examples."},
    {"name": "OWASP Top 10", "url": "https://owasp.org/www-project-top-ten/", "prompt": "Explain the OWASP Top 10 with mitigation tips."},
    {"name": "Kubernetes Docs", "url": "https://kubernetes.io/docs/home/", "prompt": "Produce a 7-bullet k8s operator quickstart for newcomers."},
    {"name": "Postgres Docs", "url": "https://www.postgresql.org/docs/", "prompt": "Summarize indexing strategies and practical guidance."},
    {"name": "Python Packaging", "url": "https://packaging.python.org/en/latest/", "prompt": "Create a senior-level packaging best practices guide."},
    {"name": "Django Docs", "url": "https://docs.djangoproject.com/en/stable/", "prompt": "Summarize the ORM and migrations with examples."},
    {"name": "Flask Docs", "url": "https://flask.palletsprojects.com/en/latest/", "prompt": "Provide a migration guide from Flask to FastAPI."},
    {"name": "FastAPI Docs", "url": "https://fastapi.tiangolo.com/", "prompt": "Generate a 5-endpoint sample API design with code sketches."},
    {"name": "Pandas Docs", "url": "https://pandas.pydata.org/docs/", "prompt": "Create a cheat-sheet of common DataFrame operations."},
    {"name": "NumPy Docs", "url": "https://numpy.org/doc/stable/", "prompt": "Summarize vectorization patterns vs Python loops."},
    {"name": "Sklearn Docs", "url": "https://scikit-learn.org/stable/", "prompt": "Pick 3 classifiers and provide trade-offs and when to use each."},
    {"name": "Matplotlib Guide", "url": "https://matplotlib.org/stable/", "prompt": "Provide a quick guide to publication-ready plots."},
    {"name": "Requests Docs", "url": "https://requests.readthedocs.io/en/latest/", "prompt": "Summarize robust HTTP client patterns, retries, and timeouts."},
    {"name": "BeautifulSoup Docs", "url": "https://www.crummy.com/software/BeautifulSoup/bs4/doc/", "prompt": "Create a scraping checklist and pitfalls to avoid."},
    {"name": "SQLite Docs", "url": "https://www.sqlite.org/docs.html", "prompt": "Explain indexing, transactions, and when to choose SQLite."},
    {"name": "Git Docs", "url": "https://git-scm.com/docs", "prompt": "Produce a cheat-sheet for daily Git with safe workflows."},
    {"name": "Docker Docs", "url": "https://docs.docker.com/", "prompt": "Create a guide for efficient Dockerfiles and caching."},
    {"name": "Keras Guide", "url": "https://keras.io/getting_started/", "prompt": "Summarize Keras essentials and model debugging tips."},
    {"name": "PyTorch Guide", "url": "https://pytorch.org/tutorials/", "prompt": "Explain training loops, autograd, and optimization basics."},
    {"name": "LangChain Docs", "url": "https://python.langchain.com/docs/", "prompt": "Map core abstractions and when to use each."},
    {"name": "Vercel Blog", "url": "https://vercel.com/blog", "prompt": "Summarize frontend performance patterns advocated by Vercel."},
    {"name": "Next.js Docs", "url": "https://nextjs.org/docs", "prompt": "Create a migration guide to App Router with key concepts."},
    {"name": "Svelte Docs", "url": "https://svelte.dev/docs/introduction", "prompt": "Summarize reactivity model and differences from React."},
    {"name": "TypeScript Docs", "url": "https://www.typescriptlang.org/docs/", "prompt": "Summarize types that improve API safety in large codebases."},
]


def run_complex_example(index_one_based: int) -> None:
    idx = index_one_based - 1
    if idx < 0 or idx >= len(COMPLEX_TASKS):
        print(f"Invalid complex example index: {index_one_based}")
        return

    task = COMPLEX_TASKS[idx]
    print(f"\n=== Complex Example {index_one_based}: {task['name']} ===")
    url = task["url"]
    prompt = task["prompt"]

    context = fetch_text_from_url(url)
    system = "You are a concise, expert technical assistant."
    user = f"Context from {url}:\n\n{context[:4000]}\n\nTask: {prompt}"

    output = generate_response(system, user)
    print(output[:4000])

