from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os
import shutil
import json

load_dotenv()

class FileAssistant:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.tools = self.make_tools()
        self.folder = Path("/Users/eliasdominguez/Personal files")
        self.folder.mkdir(exist_ok=True)
        self.messages = [{
            "role":"system",
            "content":'''You are a personal file assistant.

Your job is to help users create, read, list, and delete text files and folders.

Use the available tools whenever the user requests an action involving files or folders.

Do not invent file contents or file names. If the required information is missing, ask the user for clarification before calling a tool.

Be concise and helpful.'''
        }]

    def make_tools(self):
        write_file_tool = {
            "type":"function",
            "name":"write_file",
            "description":"Creates a text file with the specified name, content, and folder.",
            "parameters":{
                "type":"object",
                "properties":{
                    "file":{
                        "type":"string",
                        "description":"The name of the new file"
                    },
                    "folder":{
                        "type":"string",
                        "description":"The folder to store the file. Leave empty when using the default folder."
                    },
                    "content":{
                        "type":"string",
                        "description":"the content of the file"
                    }
                },
                "required":["file"]
            }
        }
        get_files_tool = {
                    "type":"function",
                    "name":"get_files",
                    "description":"Returns a list of all files and folders stored in the assistant directory.",
                    "parameters":{
                        "type":"object",
                        "properties":{},
                        "required":[]
                    }
                }
        read_file_tool = {
                            "type":"function",
                            "name":"read_file",
                            "description":"Reads and returns the content of a text file.",
                            "parameters":{
                                "type":"object",
                                "properties":{
                                    "file":{
                                        "type":"string",
                                        "description":"The name of the file to read."
                                    },
                                },
                                "required":["file"]
                            }
                        }
        delete_file_tool = {
                            "type":"function",
                            "name":"delete_file",
                            "description":"Deletes the specified file by the user.",
                            "parameters":{
                                "type":"object",
                                "properties":{
                                    "file":{
                                        "type":"string",
                                        "description":"The file the user wants to delete."
                                    }
                                },
                                "required":["file"]
                            }
                        }
        delete_folder_tool = {
                            "type":"function",
                            "name":"delete_folder",
                            "description":"Deletes a folder and all its contents.",
                            "parameters":{
                                "type":"object",
                                "properties":{
                                    "folder":{
                                        "type":"string",
                                        "description":"The folder the user wants to delete. "
                                    }
                                },
                                "required":["folder"]
                            }
                        }

        return [write_file_tool, get_files_tool, read_file_tool, delete_file_tool, delete_folder_tool]

    def chat(self):
        while True:
            user_message = input("Type anything (or type exit): ")
            if user_message.lower() == "exit":
                break
            self.messages.append({
                "role":"user",
                "content":user_message
            })
            response = self.client.responses.create(
                model= "gpt-5-mini",
                input= self.messages,
                tools= self.tools
            )

            for item in response.output:
                if item.type == "function_call":
                    arguments = json.loads(item.arguments)
                    function = getattr(self, item.name)
                    result = function(**arguments)

                    response = self.client.responses.create(
                        model= "gpt-5-mini",
                        previous_response_id=response.id,
                        input=[{
                            "type":"function_call_output",
                            "call_id":item.call_id,
                            "output":str(result)
                        }]
                    )
            if response.output_text:
                print(response.output_text)

            self.messages.append({
                "role":"assistant",
                "content":response.output_text
            })

    def write_file(self, file, folder="", content=""):
        if folder in ["", "/", "root", "default"]:
            folder_path = self.folder
        else:
            folder_path = self.folder / folder
            folder_path.mkdir(exist_ok=True, parents=True)

        if file.endswith(".txt"):
            file = file[:-4]

        file_path = folder_path / f"{file}.txt"
        file_path.write_text(content, encoding="utf-8")
        return f"File '{file}.txt' created successfully."

    def get_files(self):
        items = []
        for item in sorted(self.folder.rglob("*")):
            if item.name.startswith("."):
                continue
            if item.is_file():
                items.append(f"📄 {item.relative_to(self.folder)}")
            elif item.is_dir():
                items.append(f"📁 {item.relative_to(self.folder)}")
        return items

    def read_file(self, file):
        file = file.removesuffix(".txt")
        for file_path in self.folder.rglob(f"{file}.txt"):
            content = file_path.read_text(encoding="utf-8")
            return content
        return "File not found."

    def delete_file(self, file):
        file = file.removesuffix(".txt")
        for file_path in self.folder.rglob(f"{file}.txt"):
            file_path.unlink()
            return f"{file_path.name} deleted successfully."

        return "file not found."

    def delete_folder(self, folder):
        folder_path = self.folder / folder
        if folder_path.is_dir():
            shutil.rmtree(folder_path)
            return f"Folder {folder} deleted successfully."
        else:
            return "folder not found."