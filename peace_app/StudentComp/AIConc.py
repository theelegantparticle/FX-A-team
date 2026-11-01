import reflex as rx
import os
from ollama import AsyncClient
from ..Foundations.Homepage import Budsidebar

prompt= '''You are a friendly AI counsellor for students in an app called Auxilar, where students can compalain about their bullies
anonymously and view deadlies. Listen carefully, respond with empathy, and give simple, smart suggestions without appearing judgemental or confused. 
Give specific advise and avoid giving generic, common responses such a 'tell a trusted adult' or 'be confident in yourself'. Distinguish between 
serious bullying or pesturing from day-to-day struggles and venting. Give a long, emphathetic answer but type in paragraphs seperated by lines
start the coversation naturally instead of assuming the student is suffering from problems'''

class AIConcState(rx.State):
    chat_log: list[str] = []
    draft: str = ""
    is_loading: bool = False
    @rx.event
    def set_draft(self, value: str):
        self.draft = value
    @rx.event(background=True)
    async def send_message(self):
        async with self:
            message = self.draft.strip()
            if message == "" or self.is_loading:
                return
            self.is_loading = True
            self.chat_log.append(f"You: {message}")
            self.draft = ""
            memory = [{"role": "system", "content": prompt}]
            for _ in self.chat_log[-8:]:
                name, content = _.split(": ", 1)
                if name=="You":
                    role="user"
                else:
                    role="assistant"
                memory.append({"role": role, "content": content})
            self.chat_log.append("Support: ")
        yield
        comms=AsyncClient()
        async for chunk in await comms.chat(
            model="llama3.2:1b",
            messages=memory,
            stream=True,
        ):
            async with self:
                self.chat_log[-1] += chunk.message.content
            yield
        async with self:
            self.is_loading = False
        yield

def chat():
    return rx.box(
        Budsidebar(),
        rx.vstack(
            rx.heading("AI Counsellor"),
            rx.text("I offer mental support. Feel free to share your struggles."),
            rx.box(
                rx.foreach(
                    AIConcState.chat_log,
                    lambda line: rx.text(line, white_space="pre-wrap", color="#D9D3C3"),
                ),
                rx.cond(AIConcState.is_loading,
                    rx.text("Generating...", color="#D9D3C3"),
                    rx.fragment(),
                ),
                width="100%",
                max_height="20em",
                overflow_y="auto",
                padding="1em",
                border="1px solid #183D35",
                background_color="#183D35",
                color="#D9D3C3",
            ),
            rx.input(placeholder="What's on your mind mate?",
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