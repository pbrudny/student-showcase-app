from app import models

def test_create_student(db_session):
    s = models.Student(username="alice", full_name="Alice")
    db_session.add(s)
    db_session.commit()
    db_session.refresh(s)
    assert s.id is not None
    assert s.username == "alice"

def test_create_project_linked(db_session):
    s = models.Student(username="bob", full_name="Bob")
    db_session.add(s)
    db_session.commit()
    db_session.refresh(s)

    p = models.Project(title="Proj", description="desc", github_link="https://github.com/x", student_id=s.id)
    db_session.add(p)
    db_session.commit()
    db_session.refresh(p)

    assert p.student_id == s.id
    assert p.title == "Proj"
