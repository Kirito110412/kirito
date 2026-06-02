import pytest
from core.router import SemanticRouter
from core.config import Config
from memory.search_manager import SearchManager
from research.simulation_runner import SimulationRunner
from unittest.mock import patch, MagicMock

def test_semantic_router():
    router = SemanticRouter()

    assert router.route_query("explain quantum mechanics") == "tutor"
    assert router.route_query("I feel so stressed today") == "empathy"
    assert router.route_query("what is the capital of France") == "tutor"
    assert router.route_query("turn on the lights") == "default"

    state1 = {"messages": [{"content": "Can you simulate this physics problem?"}]}
    assert router.extract_action(state1) == "research"

    state2 = {"messages": [{"content": "Write a python script to sort an array."}]}
    assert router.extract_action(state2) == "code"

def test_config():
    assert Config.MAX_MEMORY == "8GB"
    assert "Vault" in str(Config.VAULT_DIR)

def test_search_manager():
    sm = SearchManager()
    sm.add_document("doc1", "This is a document about machine learning.")
    sm.add_document("doc2", "Deep learning is a subset of machine learning.")
    sm.add_document("doc3", "Python is a programming language.")

    results = sm.search("machine learning", top_n=2)
    assert len(results) > 0
    assert any("machine learning" in res["content"] for res in results)

def test_simulation_runner():
    runner = SimulationRunner()

    result = runner.solve_equation("x + 5 = 10", "x")
    assert 5 in result

    result2 = runner.solve_equation("x**2 - 4 = 0", "x")
    assert 2 in result2
    assert -2 in result2

from earning.asset_builder import AssetBuilder
import os

def test_asset_builder(tmpdir):
    builder = AssetBuilder(output_dir=str(tmpdir))
    files = {"index.js": "console.log('hello');", "README.md": "# Project"}

    project_dir = builder.generate_code_boilerplate("my_project", files)
    assert os.path.exists(os.path.join(project_dir, "index.js"))
    assert os.path.exists(os.path.join(project_dir, "README.md"))

    zip_path = builder.create_zip_archive(project_dir, "my_project.zip")
    assert os.path.exists(zip_path)

    copy_path = builder.generate_gumroad_copy("Super App", "A great app")
    assert os.path.exists(copy_path)
    with open(copy_path) as f:
        assert "# Super App" in f.read()

from earning.freelance_scout import FreelanceScout
@patch('earning.freelance_scout.requests.get')
def test_freelance_scout(mock_get):
    mock_response = MagicMock()
    mock_response.content = """<?xml version="1.0" encoding="UTF-8"?>
    <rss version="2.0">
      <channel>
        <item>
          <title>Test Job</title>
          <description>Job Description</description>
          <link>http://link</link>
        </item>
      </channel>
    </rss>"""
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    scout = FreelanceScout()
    jobs = scout.fetch_rss_jobs("http://example.com/rss")
    assert len(jobs) == 1
    assert jobs[0]["title"] == "Test Job"
