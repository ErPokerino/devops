from main import main


def test_main(capsys):
    """Test che la funzione main stampi il messaggio corretto."""
    main()
    captured = capsys.readouterr()
    assert "Hello from devops!" in captured.out
