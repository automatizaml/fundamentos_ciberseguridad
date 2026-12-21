"""Git real local en repo temporal propio; sin hooks, red ni configuración de usuario."""
import os,tempfile,subprocess
from pathlib import Path
def demo():
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);home=root/"home";home.mkdir();repo=root/"repo";repo.mkdir()
        env={"PATH":os.environ["PATH"],"HOME":str(home),"XDG_CONFIG_HOME":str(home),"GIT_CONFIG_NOSYSTEM":"1","GIT_CONFIG_GLOBAL":"/dev/null","GIT_TERMINAL_PROMPT":"0","GIT_AUTHOR_NAME":"Aula","GIT_AUTHOR_EMAIL":"aula@example.invalid","GIT_COMMITTER_NAME":"Aula","GIT_COMMITTER_EMAIL":"aula@example.invalid","GIT_AUTHOR_DATE":"2020-01-01T00:00:00Z","GIT_COMMITTER_DATE":"2020-01-01T00:00:00Z"}
        def git(*a):
            return subprocess.run(["git","-c","core.hooksPath=/dev/null","-c","commit.gpgsign=false",*a],cwd=repo,env=env,check=True,capture_output=True,text=True,timeout=8).stdout.strip()
        git("init","--object-format=sha1","--initial-branch=main")
        (repo/"app.txt").write_text("aula v1\n");git("add","app.txt");git("commit","-m","fixture v1")
        one=git("rev-parse","HEAD");(repo/"app.txt").write_text("aula v2\n");git("add","app.txt");git("commit","-m","fixture v2")
        two=git("rev-parse","HEAD")
        return {"sha_40":len(one)==len(two)==40,"cambio":one!=two,"padre":git("rev-parse","HEAD^")==one,"limpio":git("status","--porcelain")==""}
if __name__=="__main__":print(demo())
