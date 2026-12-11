from tutorai import translations


def test_spanish_and_english_have_the_same_keys():
    assert set(translations.TEXT["es"].keys()) == set(translations.TEXT["en"].keys())


def test_how_it_works_guide_names_the_real_buttons():
    """The guide tells testers which buttons to press, so a renamed button
    must be renamed in the guide too (it once fell behind the UI)."""
    import re

    for language, text in translations.TEXT.items():
        guide = re.sub(r"\s+", " ", text["how_it_works_body"])
        for key in (
            "new_chat_button",
            "go_to_chat_button",
            "add_goal_button",
            "hint_button",
            "report_bug_header",
            "feedback_button",
            "chats_header",
        ):
            assert text[key] in guide, f"{language}: guide doesn't mention {text[key]!r}"
        assert text["chat_placeholder"] in guide, f"{language}: chat placeholder missing"


ROLE_SCREEN_KEYS = {
    "student": [
        "screen_main_menu", "screen_chat", "screen_exercises", "screen_notes",
        "screen_progress", "screen_link_teacher", "screen_material",
        "screen_student_tests", "screen_flashcards",
        "new_chat_button", "hint_button", "save_note_button",
    ],
    "teacher": [
        "screen_main_menu", "screen_supervise", "screen_my_classes", "screen_logos",
        "screen_question_bank", "screen_announcements", "screen_exercises",
    ],
    "admin": [
        "screen_main_menu", "add_user_header", "admin_teachers_menu_header",
        "admin_students_menu_header", "screen_bug_reports", "screen_artemis",
    ],
}


def test_showcase_role_guides_name_every_screen_of_their_role():
    """Each showcase role guide walks through that role's screens, so a
    renamed or new screen must show up there too."""
    import re

    for language, text in translations.TEXT.items():
        for role, keys in ROLE_SCREEN_KEYS.items():
            guide = re.sub(r"\s+", " ", text[f"showcase_role_guide_{role}"])
            for key in keys:
                assert text[key] in guide, f"{language}/{role}: guide doesn't mention {text[key]!r}"


def test_showcase_tour_names_real_screens_and_buttons():
    import re

    for language, text in translations.TEXT.items():
        guide = re.sub(r"\s+", " ", text["showcase_guide_body"])
        for key in (
            "screen_chat", "new_chat_button", "hint_button", "screen_supervise",
            "screen_logos", "screen_student_tests", "screen_flashcards",
            "screen_artemis", "showcase_enter_button",
        ):
            assert text[key] in guide, f"{language}: tour doesn't mention {text[key]!r}"


def test_showcase_guides_say_the_assistants_are_ai_models():
    """The user asked for "(AI model)" after the assistants' names in the
    showcase guides, so a visiting teacher doesn't take them for people:
    the first mention of each name in each guide carries the label."""
    import re

    label = {"es": "(modelo de IA)", "en": "(AI model)"}
    for language, text in translations.TEXT.items():
        for key in (
            "showcase_guide_body",
            "showcase_role_guide_student",
            "showcase_role_guide_teacher",
            "showcase_role_guide_admin",
        ):
            guide = re.sub(r"\s+", " ", text[key])
            for name in ("Socrates", "Logos", "Artemis"):
                first = re.search(rf"(?<!🤖 ){name}", guide)
                if first:
                    after = guide[first.end():first.end() + 20].lstrip("*")
                    assert after.startswith(f" {label[language]}"), f"{language}/{key}/{name}"
