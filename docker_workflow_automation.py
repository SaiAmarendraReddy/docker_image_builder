import os
import time
import sys
from pathlib import Path
from github import Github
from git import Repo
from config import Config

class DockerWorkflowAutomation(Config):

    __dockerfiles = []
    __docker_compose_file = []

    """Constructs the URL for both public and private repos using the token."""
    def __get_repo_url(self):
        return f"https://{self.GITHUB_TOKEN}@github.com/{self.FULL_REPO_NAME}.git"
    
    '''Get the docker compose file'''
    def _docker_compose_path(self, path):
         # loop thorugh the folder and check for the dockerfile
        for file in path.rglob("*"):
            if not file.is_file():
                continue
            lower_name = file.name.lower()
            if lower_name in [
                "docker-compose.yml",
                "docker-compose.yaml"
            ]:
                self.__docker_compose_file.append(file)
    
    '''Get the dockerfile path'''
    def _dockerfile_path(self, path):
        # loop thorugh the folder and check for the dockerfile
        for file in path.rglob("*"):
            if (file.is_file()and (file.name.lower() == "dockerfile" or file.name.lower().find("dockerfile") != -1)):
                self.__dockerfiles.append(file)
    
    """
    Scans the repo and deploys using Docker Compose (Priority 1) 
    or Dockerfile (Priority 2).
    """
    def __deploy_logic(self,repo_path):
        path = Path(repo_path)
        # 1. Look for Docker Compose files
        self._docker_compose_path(path=path)
        
        # 2. Look for Dockerfiles
        self._dockerfile_path(path=path)

        if self.__docker_compose_file:
            target_compose = self.__docker_compose_file[0]
            self.docker_client.client_config.compose_files = [target_compose.absolute()]
            self.docker_client.client_config.compose_env_files = self.COMPOSE_ENV_FILES

            print(f"🔥 Priority 1: Found Compose file at {target_compose}")
            # self.docker_client.compose.up(file=target_compose, build=True)
            self.docker_client.compose.build(cache=False)
            print("✅ Docker Compose success build.")

        elif self.__dockerfiles:
            # check whether docker-image-name is provided, if not through error
            if not self.IMAGE_NAME:
                raise ValueError(f"please provide '--docker-image-name' argument")
            target_dockerfile = self.__dockerfiles[0]
            full_tag = f"{self.IMAGE_NAME}"
            print(f"🐳 Priority 2: Found Dockerfile at {target_dockerfile}")
            # Build the image using the folder containing the Dockerfile as context
            self.docker_client.build(context_path=target_dockerfile.parent,file=target_dockerfile, tags=[full_tag], cache=False)
            # Cleanup: Stop and remove existing container if it exists to avoid name conflict
            # if self.docker_client.container.exists(self.IMAGE_NAME):
            #     print(f"Stopping and removing old container: {self.IMAGE_NAME}")
            #     self.docker_client.container.remove(self.IMAGE_NAME, force=True)
            # Run the new container
            # self.docker_client.run(full_tag, detach=True, name=self.IMAGE_NAME, restart="always")
            print(f"✅ Container {self.IMAGE_NAME} is running with the latest changes.")
        else:
            raise ValueError(f"❌ No Docker or Compose files found. Skipping deployment.")

    """Main loop to check for new commits and trigger deployment."""
    def monitor_and_sync(self):
        g = Github(self.GITHUB_TOKEN)
        repo_url = self.__get_repo_url()
        while True:
            try:
                print(f"--- Monitoring {self.REPO_NAME} on branch '{self.BRANCH}' ---")
                # Get the latest SHA from GitHub API
                repo_api = g.get_repo(self.FULL_REPO_NAME)
                remote_branch = repo_api.get_branch(self.BRANCH)
                remote_sha = remote_branch.commit.sha
                
                if not os.path.exists(self.CLONE_REPO_PATH):
                    print(f"📦 First time setup: Cloning {self.BRANCH}...")
                    repo = Repo.clone_from(repo_url, self.CLONE_REPO_PATH, branch=self.BRANCH)
                    print(f"\nRepo Successfully cloned '{self.BRANCH}'")
                    self.__deploy_logic(self.CLONE_REPO_PATH)
                else:
                    repo = Repo(self.CLONE_REPO_PATH)
                    local_sha = repo.head.commit.hexsha

                    # Check if local code is outdated
                    if local_sha != remote_sha:
                        print(f"🚀 New commit detected: {remote_sha[:7]}. Updating...")
                        repo.remotes.origin.pull()
                        self.__deploy_logic(self.CLONE_REPO_PATH)
                    else:
                        # Optional: Print status or keep silent
                        pass
            except Exception as e:
                print(f"⚠️ Error encountered: {e}")
            
            time.sleep(self.CHECK_INTERVAL)