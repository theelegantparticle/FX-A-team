import reflex as rx
def sidebar_item(text, icon, href):
    return rx.link(
        rx.box(
            rx.hstack(
                rx.image(src=icon,
                         width="20px",
                         height="20px"),
                rx.text(text, color="inherit"),
                align="center",
            ),
            width="100%",
            padding="1rem",
            color="#D9D3C3",
            style={
                "_hover": {
                    "bg": "#D9D3C3",
                    "color": "#183D35",
                },
                "border-radius": "0.5em",
            },
        ),
        href=href,
        underline="none",
        width="100%",
    )


def MusicPlayer():
    return rx.box(
        rx.text(
            "Listen to some music here to take the edge off 💤",
            color="#D9D3C3",
        ),
        rx.audio(
            src="bg_music.mp3",
            loop=True,
            width="15em",
        ),
        position="fixed",
        bottom="1rem",
        right="1rem",
        z_index="10",
        padding="0.75rem",
        background_color="#183D35",
        border_radius="0.5rem",
    )


def Budsidebar():
    return rx.box(
         rx.vstack(
        rx.hstack(
              rx.image(src="auxilarlogo.png"),
              align="center",
        ),
    sidebar_item("Home Page", "home.png", "/studhome"),
    sidebar_item("File a complaint", "bully.png", "/studgivecomp"),
    sidebar_item("View deadlines", "deadlines.png", "/studtabview"),
    sidebar_item("Meditate", "meditation.png", "/studmed"),
    sidebar_item("AI counsellor", "AI.png","/studAI"),
    spacing="1",
    width="16em",
         ),
    position="fixed",
    left="0px",
    top="0px",
    height="100vh",
    z_index="5",
    background_color="#183D35",
    )
def Teachsidebar():
    return rx.box(
             rx.vstack(
            rx.hstack(
                  rx.image(src="auxilarlogo.png"),
                  align="center",
            ),
        sidebar_item("Home Page", "home.png", "/teachhome"),
        sidebar_item("View complaints", "bully.png", "/teachseecomp"),
        sidebar_item("Set deadlines", "deadlines.png", "/teachdeadlines"),
        sidebar_item("Meditate", "meditation.png", "/teachmed"),
        spacing="1",
        width="16em",
             ),
        position="fixed",
        left="0px",
        top="0px",
        height="100vh",
        z_index="5",
        background_color="#183D35",
        )
