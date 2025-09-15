from {{ cookiecutter.project_slug }}.utils import hello


def test_hello():
    assert hello("World") == "Hello from {{ cookiecutter.package_name }}! World"
