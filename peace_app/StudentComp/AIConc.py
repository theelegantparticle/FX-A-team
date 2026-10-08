import json
import httpx
import reflex as rx
from ..Foundations.Homepage import Budsidebar

SYSTEM_PROMPT = (
    '''You are a kind wellbeing support chatbot. Listen and offer simple coping
    ideas. Be free and try to identify the student's emotions without being too observant looking or judgemental
    Do not diagnose or prescribe. If someone is in immediate danger,
    tell them to contact emergency services or a trusted person.'''
)
class AIConcState(rx.State):
    chat_log: list[str] = []
    draft: str = ""
    error: str = ""
    is_loading: bool = False
    is_buffering: bool = False
    @rx.event
    def set_draft(self, value: str):
        self.draft = value
    @rx.event(background=True)
    async def send_message(self):
        async with self:
            message = self.draft.strip()
            if message == "" or self.is_loading:
                return
            self.error = ""
            self.is_loading = True
            self.is_buffering = True
            self.chat_log.append(f"You: {message}")
            self.draft = ""
            messages = [{"role": "system", "content": SYSTEM_PROMPT}]
            for entry in self.chat_log[-12:]:
                name, content = entry.split(": ", 1)
                role = "user" if name == "You" else "assistant"
                messages.append({"role": role, "content": content})

            self.chat_log.append("Support: ")
        yield
        try:
            reply_started = False
            async with httpx.AsyncClient(timeout=None) as client:
                async with client.stream(
                    "POST",
                    "http://localhost:11434/api/chat",
                    json={
                        "model": "llama3.2:3b",
                        "messages": messages,
                        "stream": True,
                    },
                ) as response:
                    response.raise_for_status()
                    async for line in response.aiter_lines():
                        if not line:
                            continue
                        chunk = json.loads(line)
                        text = chunk["message"]["content"]
                        if text:
                            async with self:
                                self.is_buffering = False
                                self.chat_log[-1] += text
                            reply_started = True
                            yield

            if not reply_started:
                async with self:
                    self.error = "Ollama returned an empty response. Please try again."
                    self.chat_log.pop()
        except httpx.HTTPError:
            async with self:
                self.error = "Could not reach Ollama. Check that it is running and try again."
                if self.chat_log[-1] == "Support: ":
                    self.chat_log.pop()
        finally:
            async with self:
                self.is_loading = False
                self.is_buffering = False
            yield
def chat():
    return rx.box(
        Budsidebar(),
        rx.vstack(
            rx.heading("AI Councellor"),
            rx.text("I offer mental support. Feel free to share your struggles."),
            rx.box(
                rx.foreach(AIConcState.chat_log, lambda line: rx.text(line)),
                rx.cond(
                    AIConcState.is_buffering,
                    rx.text("Thinking..."),
                    rx.fragment(),
                ),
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
                placeholder="What's on your mind mate?",
                value=AIConcState.draft,
                on_change=AIConcState.set_draft,
            ),
            rx.button(
                rx.cond(AIConcState.is_loading, "Generating...", "Send"),
                on_click=AIConcState.send_message,
            ),
            margin_left="16em",
            width="calc(100% - 16em)",
            min_height="100vh",
            padding="2em",
        ),
        width="100%",
        min_height="100vh",
    )