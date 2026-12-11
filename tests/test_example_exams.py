import pytest

from tutorai import exams, example_exams, users


@pytest.mark.parametrize("subject", sorted(example_exams.EXAMPLE_EXAMS))
def test_every_example_exam_is_well_formed(subject):
    title, questions = example_exams.EXAMPLE_EXAMS[subject]

    assert title
    assert len(questions) == 5
    for question in questions:
        options = [question[f"option_{letter}"] for letter in "abcd"]
        assert all(option.strip() for option in options), question
        assert len(set(options)) == 4, f"repeated option in {question['question_text']!r}"
        assert question["correct_option"] in "ABCD"


def test_example_exam_subjects_exist_in_the_curriculum():
    from tutorai import subjects

    all_subjects = {s for grade_subjects in subjects.GRADE_SUBJECTS.values() for s in grade_subjects}
    assert set(example_exams.EXAMPLE_EXAMS) <= all_subjects


def _teacher_with_classes(sizes: dict) -> str:
    """sizes: (grade, subject) -> number of linked students."""
    users.create_teacher("profe", "pw")
    counter = 0
    for (grade, subject), size in sizes.items():
        users.add_teaching_assignment("profe", grade, subject)
        for _ in range(size):
            counter += 1
            name = f"alumno_{counter:03d}"
            users.create_student(name, "pw", grade)
            users.link_student_to_teacher(name, "profe", grade, subject)
    return "profe"


def test_seed_example_exams_uses_the_biggest_classes_with_an_exam():
    teacher = _teacher_with_classes({
        ("1º ESO", "Matemáticas"): 12,
        ("1º ESO", "Tutoría"): 15,   # biggest, but no example exam for it
        ("1º ESO", "Música"): 10,
        ("2º ESO", "Física y Química"): 3,
    })

    assert example_exams.seed_example_exams([teacher]) == 2

    published = exams.list_published_tests_for_teacher(teacher)
    assert {(t["grade"], t["subject"]) for t in published} == {
        ("1º ESO", "Matemáticas"), ("1º ESO", "Música"),
    }
    for test in published:
        submissions = exams.list_submissions(test["id"])
        assert 0 < len(submissions) <= 12
        assert all(s["total"] == 5 for s in submissions)
        for submission in submissions:
            # Every submission has a full per-question review.
            assert len(exams.get_submission_review(test["id"], submission["student_username"])) == 5


def test_wrong_answers_become_flashcards():
    teacher = _teacher_with_classes({("1º ESO", "Matemáticas"): 15})
    example_exams.seed_example_exams([teacher])
    test = exams.list_published_tests_for_teacher(teacher)[0]

    for submission in exams.list_submissions(test["id"]):
        wrong = submission["total"] - submission["score"]
        assert len(exams.list_flashcards_for_student(submission["student_username"])) == wrong


def test_seed_example_exams_is_idempotent():
    teacher = _teacher_with_classes({("1º ESO", "Matemáticas"): 5, ("1º ESO", "Música"): 5})
    example_exams.seed_example_exams([teacher])

    assert example_exams.seed_example_exams([teacher]) == 0
    assert len(exams.list_published_tests_for_teacher(teacher)) == 2
