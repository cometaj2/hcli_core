from hcli_core.hcli import root
from hcli_core.hcli import secondaryhome
from hcli_core.hcli import document
from hcli_core.hcli import command as hcommand
from hcli_core.hcli import option
from hcli_core.hcli import execution
from hcli_core.hcli import finalexecution
from hcli_core.hcli import parameter
from hcli_core.auth.cli.authenticator import requires_authentication, requires_authorization
from hcli_core import result as r


class RootApi:
    def __init__(self, templates=None):
        self.templates = templates

    def on_get(self, req, resp):
        resp.content_type = "application/hal+json"
        resp.text = root.RootController(self.templates).serialize()

class SecondaryHomeApi:
    def on_get(self, req, resp):
        resp.content_type = "application/hal+json"
        resp.text = secondaryhome.SecondaryHomeController().serialize()

class DocumentApi:
    def on_get(self, req, resp, uid):
        command = req.params['command']

        resp.content_type = "application/hal+json"
        resp.text = document.DocumentController(uid, command).serialize()

class CommandApi:
    def on_get(self, req, resp, uid):
        command = req.params['command']
        href = req.params['href']

        resp.content_type = "application/hal+json"
        resp.text = hcommand.CommandController(uid, command, href).serialize()

class OptionApi:
    def on_get(self, req, resp, uid):
        command = req.params['command']
        href = req.params['href']

        resp.content_type = "application/hal+json"
        resp.text = option.OptionController(uid, command, href).serialize()

class ParameterApi:
    def on_get(self, req, resp, uid):
        command = req.params['command']
        href = req.params['href']

        resp.content_type = "application/hal+json"
        resp.text = parameter.ParameterController(uid, command, href).serialize()

class ExecutionApi:
    def on_get(self, req, resp, uid):
        command = req.params['command']

        resp.content_type = "application/hal+json"
        resp.text = execution.ExecutionController(uid, command).serialize()

@requires_authentication
@requires_authorization
class FinalExecutionApi:
    def on_get(self, req, resp, uid):
        command = req.params['command']

        resp.content_type = "application/octet-stream"
        result = finalexecution.FinalGetExecutionController(uid, command).serialize()

        if isinstance(result, r.CLIExecutionResult):
            resp.content_type = result.content_type
            for name, value in result.headers.items():
                resp.set_header(name, value)
            if result.status is not None:
                resp.status = falcon.code_to_http_status(result.status)
            resp.stream = result.stream
        else:
            # existing behavior, completely unchanged
            resp.content_type = "application/octet-stream"
            resp.stream = result

    def on_post(self, req, resp, uid):
        command = req.params['command']

        resp.content_type = "application/octet-stream"
        result = finalexecution.FinalPostExecutionController(uid, command, req.stream).serialize()

        if isinstance(result, r.CLIExecutionResult):
            resp.content_type = result.content_type
            for name, value in result.headers.items():
                resp.set_header(name, value)
            if result.status is not None:
                resp.status = falcon.code_to_http_status(result.status)
            resp.stream = result.stream
        else:
            # existing behavior, completely unchanged
            resp.content_type = "application/octet-stream"
            resp.stream = result
