import csv
import os

class VoteStorage:
    """Manages voter records stored in a CSV file."""

    def __init__(self, filename="votes.csv"):
        """Initialize the CSV storage file."""

        self.__filename = filename

        # Create the CSV file if it does not exist
        if not os.path.exists(self.__filename):
            try:
                with open(self.__filename, "w", newline="") as file:
                    writer = csv.writer(file)

                    # Write CSV column headings
                    writer.writerow(["voter_id", "candidate"])

            except OSError as error:raise OSError(f"Unable to create CSV file: {error}")

    def get_voted_ids(self):
        """Return a set containing all IDs that have voted."""

        voted_ids = set()

        try:
            with open(self.__filename, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:

                    voter_id = row.get("voter_id", "").strip()
                    candidate = row.get("candidate", "").strip()

                    if not voter_id.isdigit():
                        raise ValueError("Invalid voter ID in CSV.")

                    if candidate not in ["John", "Jane"]:
                        raise ValueError("Invalid candidate in CSV.")

                    if voter_id in voted_ids:
                        raise ValueError("Duplicate voter ID in CSV.")

                    voted_ids.add(voter_id)

        except csv.Error as error:
            raise ValueError(f"CSV reading error: {error}")

        return voted_ids

    def has_voted(self, voter_id):
        """Check whether a voter ID already exists in the CSV file."""

        return voter_id in self.get_voted_ids()

    def save_vote(self, voter_id, candidate):
        """Save a voter's ID and candidate selection to the CSV file."""

        # Check for duplicate IDs before saving
        if self.has_voted(voter_id):
            raise ValueError("This voter has already voted.")

        if not voter_id.isdigit():
            raise ValueError("Voter ID must contain numbers only.")

        if candidate not in ["John", "Jane"]:
            raise ValueError("Invalid candidate selection.")

        try:
            with open(self.__filename, "a", newline="") as file:
                writer = csv.writer(file)

                writer.writerow([voter_id, candidate])

        except OSError as error:
            raise OSError(f"Unable to save vote: {error}")

    def get_results(self):
        """Calculate the total votes received by each candidate."""

        results = { "John": 0, "Jane": 0}

        try:
            with open(self.__filename, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:

                    candidate = row.get("candidate", "").strip()

                    if candidate not in results:
                        raise ValueError("Invalid candidate in CSV.")

                    results[candidate] += 1

        except csv.Error as error:
            raise ValueError(f"CSV reading error: {error}")

        return results
