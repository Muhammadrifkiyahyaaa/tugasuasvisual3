import sys
from PyQt5.QtWidgets import QApplication, QMessageBox


def main():
    app = QApplication(sys.argv)

    # Set application style
    app.setStyle('Fusion')

    try:
        # Import here to catch errors
        from controllers.main_window_controller import MainWindowController

        # Create and show main window
        main_window = MainWindowController()
        main_window.show()

        sys.exit(app.exec_())
    except ModuleNotFoundError as e:
        if 'pygame' in str(e):
            QMessageBox.warning(
                None,
                "Pygame Not Installed",
                "Pygame is not installed. Alarm sounds will not work.\n\n"
                "To install pygame, run:\n"
                "pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org pygame\n\n"
                "The app will continue without sound support."
            )
            # Continue without pygame - reimport after showing warning
            try:
                from controllers.main_window_controller import MainWindowController
                main_window = MainWindowController()
                main_window.show()
                sys.exit(app.exec_())
            except Exception as e2:
                QMessageBox.critical(None, "Error", f"Failed to start application:\n{str(e2)}")
        else:
            QMessageBox.critical(None, "Error", f"Module not found:\n{str(e)}")
    except Exception as e:
        QMessageBox.critical(None, "Error", f"Failed to start application:\n{str(e)}")
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()