import reflex as rx
id = "fssss7c6-8000"
reg = "inc1"
config = rx.Config(
    app_name="peace_app",
    db_url="sqlite:///reflex.db",
    show_built_with_reflex=False,
    api_url=f"https://{id}.{reg}.devtunnels.ms",
    plugins=[
        rx.plugins.RadixThemesPlugin(),
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)
