import unittest

from validation.validator import FSMValidator
from validation.tests.mock_fsm import MockFSM, MockTransition


class TestFSMValidator(unittest.TestCase):

    # Test 1: Valid FSM
    def test_valid_fsm(self):
        fsm = MockFSM(
            states=["A", "B", "C"],
            initial_state="A",
            transitions=[
                MockTransition("A", "B", "GO"),
                MockTransition("B", "C", "NEXT")
            ]
        )

        validator = FSMValidator()
        result = validator.validate(fsm)

        self.assertTrue(result.is_valid)
        self.assertEqual(len(result.errors), 0)

    # Test 2: Empty FSM
    def test_empty_fsm(self):
        fsm = MockFSM(
            states=[],
            initial_state=None,
            transitions=[]
        )

        validator = FSMValidator()
        result = validator.validate(fsm)

        self.assertFalse(result.is_valid)
        self.assertIn(
            "FSM contains no states.",
            result.errors
        )

    # Test 3: Invalid initial state
    def test_invalid_initial_state(self):
        fsm = MockFSM(
            states=["A", "B"],
            initial_state="START",
            transitions=[]
        )

        validator = FSMValidator()
        result = validator.validate(fsm)

        self.assertFalse(result.is_valid)
        self.assertIn(
            "Initial state 'START' does not exist.",
            result.errors
        )

    # Test 4: Undefined transition state
    def test_undefined_transition_state(self):
        fsm = MockFSM(
            states=["A", "B"],
            initial_state="A",
            transitions=[
                MockTransition("A", "D", "GO")
            ]
        )

        validator = FSMValidator()
        result = validator.validate(fsm)

        self.assertFalse(result.is_valid)
        self.assertIn(
            "Transition references undefined state 'D'.",
            result.errors
        )

    # Test 5: Unreachable state
    def test_unreachable_state(self):
        fsm = MockFSM(
            states=["A", "B", "C"],
            initial_state="A",
            transitions=[
                MockTransition("A", "B", "GO")
            ]
        )

        validator = FSMValidator()
        result = validator.validate(fsm)

        self.assertTrue(result.is_valid)
        self.assertIn(
            "State 'C' is unreachable from the initial state.",
            result.warnings
        )

    # Test 6: Self-loop
    def test_self_loop(self):
        fsm = MockFSM(
            states=["A"],
            initial_state="A",
            transitions=[
                MockTransition("A", "A", "RETRY")
            ]
        )

        validator = FSMValidator()
        result = validator.validate(fsm)

        self.assertTrue(result.is_valid)
        self.assertIn(
            "State 'A' contains a self-loop.",
            result.info
        )

    # Test 7: Duplicate transition
    def test_duplicate_transition(self):
        fsm = MockFSM(
            states=["A", "B"],
            initial_state="A",
            transitions=[
                MockTransition("A", "B", "GO"),
                MockTransition("A", "B", "GO")
            ]
        )

        validator = FSMValidator()
        result = validator.validate(fsm)

        self.assertTrue(result.is_valid)
        self.assertIn(
            "Duplicate transition detected.",
            result.warnings
        )


if __name__ == "__main__":
    unittest.main()