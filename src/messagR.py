from pathlib import Path
from pathR import PathR
from datetime import datetime


class MessageR:
    MAX_LOG_LINES = 5_000
    DELETE_LOG_LINES = 1_000

    def __init__(self, name: str):
        self.path_man = PathR()
        self.name = name
        self.default_str = f'[{self.name}]: '


    def __write__(self, *messages, status: str):
        text = ''

        for msg in messages:
            text += str(msg)

        final_message = f'> {status.upper()} - ' + self.default_str + text

        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_text = f'[{timestamp}] {final_message}'

        self.__handle_log_file(log_text)


    def warning(self, *messages):
        self.__write__(*messages, status='warning')

    def error(self, *messages):
        self.__write__(*messages, status='error')

    def info(self, *messages):
        self.__write__(*messages, status='info')

    def changed(self, *messages):
        self.__write__(*messages, status='changed')

    def bad(self, *messages):
        self.__write__(*messages, status='bad')

    def good(self, *messages):
        self.__write__(*messages, status='good')

    def start(self, *messages):
        self.__write__(self.name, ' has started! ', *messages, status='start')

    def end(self):
        self.__write__(self.name, ' has ended!', status='end')

    def __handle_log_file(self, text: str):
        log_file = Path(self.path_man.get_log_path())
        log_file.parent.mkdir(parents=True, exist_ok=True)

        with log_file.open('a', encoding='utf-8') as file:
            file.write(text + '\n')

        with log_file.open('r', encoding='utf-8') as file:
            lines = file.readlines()

        if len(lines) >= self.MAX_LOG_LINES:
            lines = lines[self.DELETE_LOG_LINES:]

            with log_file.open('w', encoding='utf-8') as file:
                file.writelines(lines)
                file.writelines(f'{"=" * 20} [LOG FILE HANDLER] Removed the past {self.DELETE_LOG_LINES} lines. {"=" * 20}\n')
