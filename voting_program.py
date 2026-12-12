from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMessageBox
import vote
import voting_ID
import voting_Candidates
from vote_storage import VoteStorage


class BaseWindow(QtWidgets.QMainWindow):
    """Parent class for all voting application windows."""

    def __init__(self):
        """Initialize the base window."""

        super().__init__()


class VoteWindow(BaseWindow):
    """Displays the initial YES or NO voting question."""

    def __init__(self):
        """Initialize the YES/NO interface."""

        super().__init__()

        self.ui = vote.Ui_MainWindow()
        self.ui.setupUi(self)


class IDWindow(BaseWindow):
    """Collects the voter's identification number."""

    def __init__(self):
        """Initialize the voter ID interface."""

        super().__init__()

        self.ui = voting_ID.Ui_MainWindow()
        self.ui.setupUi(self)


class CandidateWindow(BaseWindow):
    """Displays the available candidates."""

    def __init__(self):
        """Initialize the candidate selection interface."""

        super().__init__()

        self.ui = voting_Candidates.Ui_MainWindow()
        self.ui.setupUi(self)


class VotingProgram:
    """Controls the voting process and application windows."""

    def __init__(self):
        """Initialize voting storage, windows, and button connections."""

        #Create CSV storage
        self.__storage = VoteStorage()

        #Store the current voter's ID
        self.__current_voter = None

        #Create the three windows
        self.__vote_window = VoteWindow()
        self.__id_window = IDWindow()
        self.__candidate_window = CandidateWindow()

        #Connect YES/NO window buttons
        self.__vote_window.ui.pushButton.clicked.connect(self.check_vote)
        self.__vote_window.ui.pushButton_2.clicked.connect(self.finish_voting)

        #Connect voter ID window button
        self.__id_window.ui.pushButton.clicked.connect(self.check_id)

        #Connect candidate window buttons
        self.__candidate_window.ui.pushButton.clicked.connect(self.cast_vote)

        self.__candidate_window.ui.pushButton_2.clicked.connect(self.finish_voting)

        #Display the first window
        self.__vote_window.show()

    def check_vote(self):
        """Check whether the user wants to participate in voting"""

        if self.__vote_window.ui.radioButton.isChecked():

            #Clear the previous selection
            self.__vote_window.ui.radioButton.setChecked(False)
            self.__vote_window.ui.radioButton_2.setChecked(False)

            #Open the ID window
            self.__vote_window.hide()
            self.__id_window.show()

        elif self.__vote_window.ui.radioButton_2.isChecked():

            #End voting
            self.finish_voting()

        else:
            QMessageBox.warning(self.__vote_window, "Selection Required", "Please select YES or NO.")

    def check_id(self):
        """Validate the entered voter ID and check for duplicate votes."""

        voter_id = self.__id_window.ui.lineEdit.text().strip()

        #Check for an empty ID or nonnumeric characters
        if not voter_id.isdigit():
            QMessageBox.warning(self.__id_window, "Invalid ID", "Please enter a valid ID using numbers only.")

            self.__id_window.ui.lineEdit.clear()
            return

        try:
            #Check whether the ID has already voted
            if self.__storage.has_voted(voter_id):
                QMessageBox.warning(self.__id_window, "Duplicate Vote", "This ID has already voted.")

                self.__id_window.ui.lineEdit.clear()
                return

        except (OSError, ValueError) as error:

            QMessageBox.critical(self.__id_window, "Storage Error", str(error))
            return

        #Store the current voter ID
        self.__current_voter = voter_id

        #Open candidate selection window
        self.__id_window.hide()
        self.__candidate_window.show()

    def cast_vote(self):
        """Record the selected candidate and return to the first window."""

        #Determine which candidate was selected
        if self.__candidate_window.ui.radioButton.isChecked():

            candidate = "John"

        elif self.__candidate_window.ui.radioButton_2.isChecked():

            candidate = "Jane"

        else:

            QMessageBox.warning(self.__candidate_window, "Selection Required", "Please select a candidate.")
            return

        try:
            #Save the vote in the CSV file
            self.__storage.save_vote(self.__current_voter, candidate)

        except (OSError, ValueError) as error:

            QMessageBox.critical(self.__candidate_window, "Voting Error", str(error))
            return

        #Display confirmation
        QMessageBox.information(self.__candidate_window, "Vote Recorded",
                                f"Your vote for {candidate} has been recorded successfully!")

        #Clear candidate selections
        self.__candidate_window.ui.radioButton.setChecked(False)
        self.__candidate_window.ui.radioButton_2.setChecked(False)

        #Clear previous voter information
        self.__id_window.ui.lineEdit.clear()
        self.__current_voter = None

        #Return to the first window
        self.__candidate_window.hide()
        self.__vote_window.show()

    def finish_voting(self):
        """End the voting process and display the final results."""

        try:
            #Retrieve results from the CSV file
            results = self.__storage.get_results()

            john_votes = results["John"]
            jane_votes = results["Jane"]

            total_votes = john_votes + jane_votes

            #Display final results
            QMessageBox.information(self.__vote_window, "Voting Results",
                                    f"Voting has ended!\n\nJohn: {john_votes} votes\nJane: {jane_votes} votes\n\n Total Votes: {total_votes}")

        except (OSError, ValueError) as error:

            QMessageBox.critical(self.__vote_window, "Results Error", str(error))

        #Close the application
        QtWidgets.QApplication.quit()
