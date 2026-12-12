import sys
from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMessageBox
from voting_program import VotingProgram

def main():
    """Start the voting application."""

    app = QtWidgets.QApplication(sys.argv)

    try:
        #Create the voting program
        program = VotingProgram()

        # Keep the program available while the application runs
        app.program = program

        #Start the application
        sys.exit(app.exec())

    except (OSError, ValueError) as error:

        QMessageBox.critical(None,"Application Error",f"Unable to start the voting application:\n{error}" )

        sys.exit(1)


if __name__ == "__main__":
    main()
