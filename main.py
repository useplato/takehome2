from typing import List
from models import Session
from tests import test_cases

class Validator:
  # add anything you want

	def validate(mutations) -> bool:
		return False



def create_validator(sessions: List[Session]) -> Validator:
	return Validator()


def run_tests():
	for test_case in test_cases:
		validator = create_validator(test_case.sessions)
		for session in test_case.sessions:
			assert validator.validate(session.mutations) == session.correct
