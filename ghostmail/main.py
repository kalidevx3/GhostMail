import typer
import time
import questionary
from rich import print
from rich.table import Table

from ghostmail.email_client import criar_conta, get_inbox, read_email
from ghostmail.storage import salvar_dados, carregar_dados
from ghostmail.utils import extrair_link
from ghostmail.browser import abrir_link

app = typer.Typer(invoke_without_command=True)

def banner():
    print(r"""
[bold green]
 ██████╗ ██╗  ██╗ ██████╗ ███████╗████████╗███╗   ███╗ █████╗ ██╗██╗     
██╔════╝ ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝████╗ ████║██╔══██╗██║██║     
██║  ███╗███████║██║   ██║███████╗   ██║   ██╔████╔██║███████║██║██║     
██║   ██║██╔══██║██║   ██║╚════██║   ██║   ██║╚██╔╝██║██╔══██║██║██║     
╚██████╔╝██║  ██║╚██████╔╝███████║   ██║   ██║ ╚═╝ ██║██║  ██║██║███████╗
 ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝   ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝╚══════╝
[/bold green]
[bold]GhostMail CLI - Interactive Mode[/bold]
""")

# =========================
# FUNÇÕES REUTILIZÁVEIS
# =========================

def cmd_gerar():
    conta = criar_conta()
    if not conta:
        print("[red]Erro ao criar conta[/red]")
        return

    salvar_dados(conta)
    print(f"[green]Email:[/green] {conta['email']}")
    print(f"[yellow]Senha:[/yellow] {conta['senha']}")

def cmd_inbox():
    dados = carregar_dados()
    if not dados:
        print("[red]Nenhum email gerado[/red]")
        return

    msgs = get_inbox(dados["token"])
    if not msgs:
        print("[yellow]Inbox vazia[/yellow]")
        return

    table = Table(title="📥 Inbox")
    table.add_column("ID", style="cyan")
    table.add_column("Assunto", style="magenta")

    for msg in msgs:
        table.add_row(str(msg["id"]), msg["subject"])

    print(table)

def cmd_ler():
    dados = carregar_dados()
    if not dados:
        print("[red]Nenhum email[/red]")
        return

    mail_id = questionary.text("Digite o ID do email:").ask()
    msg = read_email(dados["token"], mail_id)

    corpo = msg.get("text") or msg.get("html")
    print("\n[bold]Conteúdo:[/bold]\n")
    print(corpo)

def cmd_auto():
    dados = carregar_dados()
    if not dados:
        print("[red]Nenhum email[/red]")
        return

    print("[blue]Aguardando email...[/blue]")
    vistos = set()

    while True:
        msgs = get_inbox(dados["token"])

        for msg in msgs:
            if msg["id"] in vistos:
                continue

            vistos.add(msg["id"])
            msg_data = read_email(dados["token"], msg["id"])
            corpo = msg_data.get("text") or msg_data.get("html")

            link = extrair_link(corpo)

            if link:
                print(f"[green]Link encontrado:[/green] {link}")
                abrir_link(link)
                return

        time.sleep(5)

# =========================
# MENU INTERATIVO
# =========================

def menu():
    while True:
        escolha = questionary.select(
            "Escolha uma opção:",
            choices=[
                "📧 Gerar email",
                "📥 Ver inbox",
                "📖 Ler email",
                "🤖 Auto capturar link",
                "❌ Sair"
            ]
        ).ask()

        if escolha == "📧 Gerar email":
            cmd_gerar()

        elif escolha == "📥 Ver inbox":
            cmd_inbox()

        elif escolha == "📖 Ler email":
            cmd_ler()

        elif escolha == "🤖 Auto capturar link":
            cmd_auto()

        elif escolha == "❌ Sair":
            print("[red]Saindo...[/red]")
            break

# =========================
# CLI + MENU
# =========================

@app.callback()
def main(ctx: typer.Context):
    banner()

    if ctx.invoked_subcommand is None:
        menu()

# =========================
# COMANDOS CLI (mantém também)
# =========================

@app.command()
def gerar():
    cmd_gerar()

@app.command()
def inbox():
    cmd_inbox()

@app.command()
def ler():
    cmd_ler()

@app.command()
def auto():
    cmd_auto()

if __name__ == "__main__":
    app()