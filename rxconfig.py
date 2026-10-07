import reflex as rx

config = rx.Config(
    app_name="peace_app",
    db_url="sqlite:///reflex.db",
    show_built_with_reflex=False,
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
        rx.plugins.RadixThemesPlugin(),
    ]
)