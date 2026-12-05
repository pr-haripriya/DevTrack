from django.http import JsonResponse
from django.shortcuts import render
from issues.models import Reporter, Issue, CriticalIssue, LowPriorityIssue
from rest_framework.response import Response
from rest_framework.views import APIView
import json
from typing import override
from pathlib import Path

REPORTERS_FILE = "issues/files/reporters.json"
ISSUES_FILE = "issues/files/issues.json"

def read_json(json_file_name):
    if not Path(json_file_name).is_file():
        return False
    with open(json_file_name,"r") as file:
        content = file.read()
        if content:
            return json.loads(content)
        else:
            return []

def write_json(json_file_name, request):
    contents = read_json(json_file_name)
    if not contents:
        contents = []
    contents.append(request)
    with open(json_file_name, "w") as file:
        json.dump(contents, file, indent = 2)
    return contents

# Create your views here.
class ReporterView(APIView):
    @override
    def get(self,request):
        contents = read_json(REPORTERS_FILE)
        if contents == False:
            return JsonResponse({"error":"File not found"}, status=404)
        reporter_id = request.GET.get('id')
        if reporter_id is not None:
            try:
                reporter_id = int(reporter_id)
            except ValueError as e:
                return JsonResponse({"error": str(e)}, status = 400)

        if not reporter_id:
            return JsonResponse(contents, status = 200, safe = False)
        else:
            reporter = []
            for field in contents:
                if(int(field["id"]) == reporter_id):
                    reporter.append(field)
            if len(reporter) == 0:
                return JsonResponse({"error":"No reporters found"}, status = 404)
            elif len(reporter) > 1:
                return JsonResponse({"error" : "Duplicate entries found. Invalid"}, status = 400)
            else:
                return JsonResponse(reporter[0], status = 200, safe = False)

    @override
    def post(self, request):
        data = request.data
        reporter = Reporter(data.get("id"), data.get("name",""), data.get("email",""), data.get("team",""))
        try:
            reporter.validate()
        except ValueError as e:
            return JsonResponse({"error": str(e)}, status = 400)
        write_json(REPORTERS_FILE, reporter.to_dict())
        response_data = reporter.to_dict()
        return JsonResponse(response_data, status = 201, safe=False)

class IssueView(APIView):
    @override
    def get(self,request):
        contents = read_json(ISSUES_FILE)
        if contents == False:
            return JsonResponse({"error" :"File not found"}, status=404)
        issue_id = request.GET.get('id')
        if issue_id is not None:
            try:
                issue_id = int(issue_id)
            except ValueError as e:
                return JsonResponse({"error": str(e)}, status = 400)
        if not issue_id:
            status = request.GET.get('status')
            if status is not None:
                status = str(status)
            if not status:
                return JsonResponse(contents, status = 200, safe=False)
            else:
                issues = []
                for field in contents:
                    if((field.get("status") or "").lower() == status.lower()):
                        issues.append(field)
                return JsonResponse(issues, status = 200, safe=False)
        else:
            issues = []
            for field in contents:
                if(int(field["id"]) == issue_id):
                    issues.append(field)
            if len(issues) == 0:
                return JsonResponse({"error":"No Issues found"}, status = 404)
            elif len(issues) > 1:
                return JsonResponse({"error":"Duplicate entries found. Invalid"}, status = 400)
            else:
                return JsonResponse(issues[0], status = 200, safe=False)

    @override
    def post(self, request):
        data = request.data
        if data.get("priority","") == 'critical':
            issue = CriticalIssue(data.get("id"), data.get("title",""), data.get("description",""), data.get("status",""), data.get("priority",""), data.get("reporter_id"), data.get("created_at",None))
        elif data.get("priority","") == 'low':
            issue = LowPriorityIssue(data.get("id"),data.get("title",""), data.get("description",""), data.get("status",""), data.get("priority",""), data.get("reporter_id"), data.get("created_at",None))
        else:
            issue = Issue(data.get("id"),data.get("title",""), data.get("description",""), data.get("status",""), data.get("priority",""), data.get("reporter_id"), data.get("created_at",None))
        try:
            issue.validate()
        except ValueError as e:
            return JsonResponse({"error": str(e)}, status = 400)
        write_json(ISSUES_FILE, issue.to_dict())
        response_data = issue.to_dict()
        response_data['message'] = issue.describe()
        return JsonResponse(response_data, status = 201, safe=False)