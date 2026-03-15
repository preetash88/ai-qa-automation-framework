import os

from aiohttp.web_fileresponse import content_type
from playwright.sync_api import Page, expect


def test_ai_chatbot_mocked_response(page: Page):
    """
    E2E UI Test that intercepts the frontend's call to the AI backend
    and mocks the response, saving API costs and avoiding rate limits.
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))
    html_file_path = f"file:///{os.path.join(project_root, 'app', 'chat.html').replace(chr(92), "/")}"

    page.route("**/v1/chat", lambda route: route.fulfill(
        status=200,
        content_type="application/json",
        body='{"reply": "This is a brilliantly mocked response from Playwright! No tokens were harmed in the making of this test. 🎭"}'
    ))

    page.goto(html_file_path)

    page.get_by_test_id("chat-input").fill("Write a 500-page book on Quantum Physics.")
    page.get_by_test_id("send-button").click()

    mocked_message = page.get_by_test_id("ai-message")

    expect(mocked_message).to_be_visible()
    expect(mocked_message).to_contain_text("brilliantly mocked response")

    page.screenshot(path="mocked_chat_success.png")
