 
import asyncio
import json
from urllib.error import URLError
from urllib.request import Request, urlopen

import reflex as rx


SYSTEM_PROMPT = (
    "You are a kind wellbeing support chatbot. Listen and offer simple coping "
    "ideas. Be free and try to identify the student's emotions without being too observant looking or judgemental"
    "Do not diagnose or prescribe. If someone is in immediate danger, "
    "tell them to contact emergency services or a trusted person."
)


def ask_ollama(messages):
    data = json.dumps({
        "model": "llama3.2:3b",
        "messages": messages,
        "stream": False,
    }).encode("utf-8")

    request = Request(
        "http://localhost:11434/api/chat",
        data=data,
        headers={"Content-Type": "application/json"},
    )
    with urlopen(request) as response:
        result = json.loads(response.read())
    return result["message"]["content"]


class AIConcState(rx.State):
    chat_log: list[str] = []
    draft: str = ""
    error: str = ""
    is_loading: bool = False

    @rx.event
    def set_draft(self, value: str):
        self.draft = value

    @rx.event
    async def send_message(self):
        message = self.draft.strip()
        if message == "" or self.is_loading:
            return

        self.error = ""
        self.is_loading = True
        self.chat_log.append(f"You: {message}")
        self.draft = ""

        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        for entry in self.chat_log[-12:]:
            name, content = entry.split(": ", 1)
            role = "user" if name == "You" else "assistant"
            messages.append({"role": role, "content": content})

        try:
            reply = await asyncio.to_thread(ask_ollama, messages)
        except (URLError, TimeoutError):
            self.error = "Ollama is not running. Start Ollama and try again."
        else:
            self.chat_log.append(f"Support: {reply}")
        finally:
            self.is_loading = False


def chat():
    return rx.vstack(
        rx.heading("AI Councellor"),
        rx.text("I offer mental support. Feel free to share your struggles."),
        rx.box(
            rx.foreach(AIConcState.chat_log, lambda line: rx.text(line)),
            width="100%",
            max_height="20em",
            overflow_y="auto",
            padding="1em",
            border="1px solid gray",
        ),
        rx.cond(
            AIConcState.error != "",
            rx.text(AIConcState.error, color="red"),
            rx.fragment(),
        ),
        rx.input(
            placeholder="What's on your mind?",
            value=AIConcState.draft,
            on_change=AIConcState.set_draft,
        ),
        rx.button(
            rx.cond(AIConcState.is_loading, "Thinking...", "Send"),
            on_click=AIConcState.send_message,
        ),
    )