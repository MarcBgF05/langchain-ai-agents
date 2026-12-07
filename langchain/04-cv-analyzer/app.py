from utils.env import load_env

if __name__ == "__main__":
    load_env()

    from ui.streamlit_ui import main

    main()
