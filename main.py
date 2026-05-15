from argparse import ArgumentParser
from docker_workflow_automation import DockerWorkflowAutomation
from tabulate import tabulate
from os import getenv

docker_flow_automation_instance = DockerWorkflowAutomation()

docker_flow_automation_instance.GITHUB_TOKEN = getenv("GITHUB_TOKEN")
docker_flow_automation_instance.CHECK_INTERVAL = 60 * 5 # every 5 minutes check the repo whether new code is publish or not.

# printing in the console
table_headers = ["options","values"]
table_data = []

def main():
    try:
        arg_parser = ArgumentParser(
            conflict_handler="error",
            argument_default=None,
            prefix_chars="--",
            prog="Clone Repo and build the docker images based on provided docker compose file",
            usage='''uv run main.py --repo-name [repo_name] --branch [branch] --docker-compose-file [file_name.yml] --docker-version-file [file_name] --docker_compose_env [file name with path]  --docker-file [docker file path] --docker_image_name [image name]'''
        )
        arg_parser.add_argument("--repo-name",required=True, help="pass the repo name ie., username/repo_name, Ex: kumar/helloworld")
        arg_parser.add_argument("--branch",required=True, help="pass the branch name i.e., staging, main, master")
        arg_parser.add_argument("--docker-compose-env",action="append", required=False, default=None, help="If we have compose env file, then we can use this option to pass the env values to it.")
        arg_parser.add_argument("--docker-image-name",help="if we are building the image based on dockerfile, then docker image name is required")
        # arg_parser.add_argument("--docker-compose-file",required=False, default=None, help="If we have docker-comopse-file then we can use this option to create/build the docker image.")
        # print(arg_parser.print_help())
        args = arg_parser.parse_args()
        # assign value to it
        docker_flow_automation_instance.FULL_REPO_NAME = args.repo_name
        docker_flow_automation_instance.BRANCH = args.branch
        docker_flow_automation_instance.COMPOSE_ENV_FILES = args.docker_compose_env if args.docker_compose_env else []
        '''if we have dockerfile for that we need give the image name'''
        if args.docker_image_name:
            docker_flow_automation_instance.IMAGE_NAME = args.docker_image_name
            table_data.append(["docker-image-name",docker_flow_automation_instance.IMAGE_NAME])

        table_data.append(["repo-name",docker_flow_automation_instance.FULL_REPO_NAME])
        table_data.append(["branch",docker_flow_automation_instance.BRANCH])
        table_data.append(["docker-compose-env",docker_flow_automation_instance.COMPOSE_ENV_FILES])
        print(tabulate(table_data, headers=table_headers, tablefmt="grid"))
        # build the docker image
        docker_flow_automation_instance.monitor_and_sync()
    except Exception as e:
        print(f"error \t {e}")


# arg_parser.add_argument("--docker-file",required=False, default=None,help="If we have only dockerfile then we can use this option.")
# arg_parser.add_argument("--docker-image-name", required=False, default=None, help="if we specify --docker-file, then this option will be manditory. eg: --docker-image-name Test_frontend")
# arg_parser.add_argument("--docker-version-file",required=False, default=None, help="if we specify --docker-compose-file, then this option will be manditory.")

# class RepoDetails(TypedDict):
#     repo_id: int
#     repo_full_name: str
#     repo_instance: Repository

# class RepoInfo(TypedDict, total=False):
#     pass  # Dynamic key structure: {repo_name: RepoDetails}

# # =========================
# # Repository Details
# # =========================
# REPO_NAME = "SaiAmarendra/image_prompt_generator"

# # =========================
# # Clone Directory
# # =========================
# CLONE_DIR = "./image_prompt_generator"



# class CloneRepo:
#     _REPO_NAME = None
#     _CLONE_DIR = None
#     _GITHUB_TOKEN = None
#     _list_repos: list[Repository] = []
#     repo_details: RepoDetails = None
#     branch: Branch = None
#     clone_dir_path: str = ""
    
#     def __init__(self):
#         auth =  Auth.Token(GITHUB_TOKEN)
#         self.git_instance = Github(auth=auth)

#     '''Repo name to clone'''
#     @property
#     def repo_name(self):
#         return self._repo_name
    
#     @repo_name.setter
#     def repo_name(self, repo_name: str | None = None):
#         self._repo_name = repo_name.strip() if repo_name else None
#         self.__get_list_of_repos()

#     ''' From which branch need to clone. '''
#     @property
#     def branch_name(self):
#         return self._branch_name    
    
#     @branch_name.setter
#     def branch_name(self, branch_name: str | None):
#         self._branch_name = branch_name.strip() if branch_name else None
#         self.__check_branch()

#     ''' Docker file path property '''
#     @property
#     def docker_file(self):
#         return self._docker_file
    
#     @docker_file.setter
#     def docker_file(self, docker_file):
#         self._docker_file = docker_file

#     '''docker image name'''
#     @property
#     def docker_image_name(self):
#         return self._docker_image_name
    
#     @docker_image_name.setter
#     def docker_image_name(self, docker_image_name):
#         self._docker_image_name = docker_image_name

#     '''Docker compose file'''
#     @property
#     def docker_compose_file(self):
#         return self._docker_compose_file
    
#     @docker_compose_file.setter
#     def docker_compose_file(self, docker_compose_file):
#         self._docker_compose_file = docker_compose_file
    
#     '''docker image version file'''
#     @property
#     def docker_version_file(self):
#         return self._docker_version_file
    
#     @docker_version_file.setter
#     def docker_version_file(self, docker_version_file):
#         self._docker_version_file = docker_version_file

#     '''docker compse env file'''
#     @property
#     def docker_compose_env(self):
#         return self._docker_compose_env

#     @docker_compose_env.setter
#     def docker_compose_env(self, docker_compose_env):
#         self._docker_compose_env = docker_compose_env


#     '''Get list of repos based on user token'''
#     def __get_list_of_repos(self):
#         is_repo_exist = False
#         # if none through error
#         if self._repo_name == None:
#             raise ValueError("Repo Name Shouldn't be None")
#         # get the repo list
#         self._list_repos =  self.git_instance.get_user().get_repos()
#         # get only repo names
#         for repo in self._list_repos:
#             is_repo_exist = self._repo_name == repo.name.strip()
#             if is_repo_exist:
#                 self.repo_details = {"repo_id" : repo.id, "repo_full_name": repo.full_name, "repo_instance": repo}
#                 break
#          # if repo_name not found through error
#         if (not is_repo_exist):
#             raise ValueError(f"'{self._repo_name}' Repo Name Not Found")

#     '''check branch name, if not exist it will raise error, else it will get the branch'''
#     def __check_branch(self):
#         try:
#             # if no branch name specify through error:
#             if self._branch_name == None:
#                 raise ValueError("Branch name shouldn't be None")
#             self.branch = self.repo_details['repo_instance'].get_branch(self._branch_name)
#         except UnknownObjectException as ue:
#             raise ValueError(f"'{self._branch_name}' Branch Not Found")
    
#     '''Clone the repo.
#     It will create a folder & it will clone the repo to that folder.
#      if already that folder exist it will delete that folder and re-clone the repo. '''
#     def __clone_repo(self):
#         print("clonning the repo")
#         clone_url = self.repo_details['repo_instance'].clone_url.replace( "https://",f"https://{GITHUB_TOKEN}@")
#         print(self.repo_details['repo_instance'].name)
#         self.clone_dir_path = f"./{self.repo_details['repo_instance'].name}"
#         # if already exist delete the old dir and re-clone it
#         self.__delete_dir()
#         print("Cloning repository...")
#         Repo.clone_from(
#             clone_url,
#             to_path=self.clone_dir_path,
#             branch= self.branch.name,
#             single_branch=True
#         )
#         print("Cloning repository Done.")
    
#     def __delete_dir(self):
#         if os.path.exists(self.clone_dir_path):
#             print(f"Deleting {self.clone_dir_path}...")
#             rmtree(self.clone_dir_path)
#             print(f"Deleted '{self.clone_dir_path}'.")

#     '''Build the docker image'''
#     def build_docker_image(self):
#         '''Clone the repo'''
#         self.__clone_repo()

#         linux_cmd = ["sudo","docker","compose"]
#         windows_cmd = ["docker","compose"]

#         if self.docker_compose_file:
#             cmd = ["-f",f"{self.clone_dir_path}/{self.docker_compose_file}", "--env-file",f"{self.clone_dir_path}/{self.docker_version_file}"]
#             linux_cmd.extend(cmd)
#             windows_cmd.extend(cmd)
#         if self.docker_compose_env:
#             cmd = ["--env-file",f"{self.docker_compose_env}"]
#             linux_cmd.extend(cmd)
#             windows_cmd.extend(cmd)
        
#         cmd = ["build","--no-cache"]
#         linux_cmd.extend(cmd)
#         windows_cmd.extend(cmd)
#         # print("commands", linux_cmd)
#         sub_process_result = CommandRunner.run(linux_cmd=linux_cmd, windows_cmd="", sudo_password="!Sai@1998@")
#         print("\n outpur", sub_process_result.stdout)
#         print("\n\n\n error ", sub_process_result.stderr)

#     '''Save the image in a folder'''


# def main():
#     try:
#         '''search for docker compose file in the folder , 
#         search for docker compose file in the cloned repo, 
#         if not exist through error, if user provide any file search for that custom docker file,
#         Get docker image_version file and docker-compose.yml'''
        # arg_parser = ArgumentParser(
        #     conflict_handler="error",
        #     argument_default=None,
        #     prefix_chars="--",
        #     prog="Clone Repo and build the docker images based on provided docker compose file",
        #     usage='''uv run main.py --repo-name [repo_name] --branch [branch] --docker-compose-file [file_name.yml] --docker-version-file [file_name] --docker_compose_env [file name with path]  --docker-file [docker file path] --docker_image_name [image name]'''
        # )
        # arg_parser.add_argument("--repo-name",required=True)
        # arg_parser.add_argument("--branch",required=True)
        # arg_parser.add_argument("--docker-file",required=False, default=None,help="If we have only dockerfile then we can use this option.")
        # arg_parser.add_argument("--docker-image-name", required=False, default=None, help="if we specify --docker-file, then this option will be manditory. eg: --docker-image-name Test_frontend")
        # arg_parser.add_argument("--docker-compose-file",required=False, default=None, help="If we have docker-comopse-file then we can use this option to create/build the docker image.")
        # arg_parser.add_argument("--docker-compose-env",required=False, default=None, help="If we have compose env file, then we can use this option to pass the env values to it.")
        # arg_parser.add_argument("--docker-version-file",required=False, default=None, help="if we specify --docker-compose-file, then this option will be manditory.")
#         # # print(arg_parser.prog)
        # print(arg_parser.print_help())
        # # args = arg_parser.parse_args()
#         user_passed_args = arg_parser.parse_args()
#         # if user_passed_args.docker_compose_file is None and user_passed_args.docker_file is None:
#         #     raise ValueError(f"\'--docker-compose-file\' or \'docker-file\' need to specify.")

#         '''if user not provided either docker-compose-file or docker-file raise the error'''
#         if not user_passed_args.docker_compose_file and not user_passed_args.docker_file:
#             raise ValueError(f"Either \"--docker-compose-file\" or \"--docker-file\" need to specify.")

#         '''if user specify docker compose file but not specify docker-version-file raise error'''
#         if user_passed_args.docker_compose_file and not user_passed_args.docker_version_file:
#             raise ValueError(f"please mention --docker-version-file option is required, please provide the docker image version file.")
        
#         '''if user specify dockerfile but not provided docker-image-name, then raise error'''
#         if user_passed_args.docker_file and not user_passed_args.docker_image_name:
#             raise ValueError(f"please mention --docker_image_name option is required, please provide the docker image name.")

#         ''' Clone the repo by passing the args '''
#         clone_repo_instance = CloneRepo()
#         clone_repo_instance.repo_name = user_passed_args.repo_name
#         clone_repo_instance.branch_name = user_passed_args.branch
#         '''if we have docker-compose-file then assign to clone_repo_instance'''
#         if user_passed_args.docker_compose_file:
#             clone_repo_instance.docker_compose_file = user_passed_args.docker_compose_file
#             clone_repo_instance.docker_version_file = user_passed_args.docker_version_file

#         '''if we have docker-file then assign to clone_repo_instance'''
#         if user_passed_args.docker_file:
#             clone_repo_instance.docker_file = user_passed_args.docker_file
#             clone_repo_instance.docker_image_name = user_passed_args.docker_image_name

#         if user_passed_args.docker_compose_env:
#             clone_repo_instance.docker_compose_env = user_passed_args.docker_compose_env

#         '''Build the docker image'''
#         clone_repo_instance.build_docker_image()
#         # print("clone repo instance data")
#         #  docker_compose_file_name = "docker-compose.yml", docker_image_version_file_name= ".docker.image_version", docker_compose_env_path= ".docker-compose.env"
#     except Exception as e:
        # print("\n ERROR :- ",e)

if __name__ == "__main__":
    main()
