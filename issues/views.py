import json
import os

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import (
    Reporter,
    Issue,
    CriticalIssue,
    LowPriorityIssue
)

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

REPORTERS_FILE = os.path.join(
    BASE_DIR,
    "reporters.json"
)

ISSUES_FILE = os.path.join(
    BASE_DIR,
    "issues.json"
)


def read_json(file_path):

    if not os.path.exists(file_path):
        return []

    with open(file_path, "r") as f:

        try:
            return json.load(f)

        except:
            return []


def write_json(file_path, data):

    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)


@csrf_exempt
def reporters(request):

    if request.method == "POST":

        try:
            data = json.loads(request.body)

            reporter = Reporter(
                data["id"],
                data["name"],
                data["email"],
                data["team"]
            )

            reporter.validate()

            reporters_data = read_json(
                REPORTERS_FILE
            )

            reporters_data.append(
                reporter.to_dict()
            )

            write_json(
                REPORTERS_FILE,
                reporters_data
            )

            return JsonResponse(
                reporter.to_dict(),
                status=201
            )

        except ValueError as e:

            return JsonResponse(
                {"error": str(e)},
                status=400
            )

    elif request.method == "GET":

        reporter_id = request.GET.get("id")

        reporters_data = read_json(
            REPORTERS_FILE
        )

        if reporter_id:

            for reporter in reporters_data:

                if reporter["id"] == int(reporter_id):

                    return JsonResponse(
                        reporter,
                        status=200
                    )

            return JsonResponse(
                {"error": "Reporter not found"},
                status=404
            )

        return JsonResponse(
            reporters_data,
            safe=False,
            status=200
        )

    return JsonResponse(
        {"error": "Method not allowed"},
        status=405
    )


@csrf_exempt
def issues(request):

    if request.method == "POST":

        try:
            data = json.loads(request.body)

            if data["priority"] == "critical":

                issue = CriticalIssue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    data["priority"],
                    data["reporter_id"]
                )

            elif data["priority"] == "low":

                issue = LowPriorityIssue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    data["priority"],
                    data["reporter_id"]
                )

            else:

                issue = Issue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    data["priority"],
                    data["reporter_id"]
                )

            issue.validate()

            issues_data = read_json(
                ISSUES_FILE
            )

            issues_data.append(
                issue.to_dict()
            )

            write_json(
                ISSUES_FILE,
                issues_data
            )

            response_data = issue.to_dict()

            response_data["message"] = (
                issue.describe()
            )

            return JsonResponse(
                response_data,
                status=201
            )

        except ValueError as e:

            return JsonResponse(
                {"error": str(e)},
                status=400
            )

    elif request.method == "GET":

        issues_data = read_json(
            ISSUES_FILE
        )

        issue_id = request.GET.get("id")
        status_filter = request.GET.get("status")

        if issue_id:

            for issue in issues_data:

                if issue["id"] == int(issue_id):

                    return JsonResponse(
                        issue,
                        status=200
                    )

            return JsonResponse(
                {"error": "Issue not found"},
                status=404
            )

        if status_filter:

            filtered_issues = []

            for issue in issues_data:

                if issue["status"] == status_filter:
                    filtered_issues.append(issue)

            return JsonResponse(
                filtered_issues,
                safe=False,
                status=200
            )

        return JsonResponse(
            issues_data,
            safe=False,
            status=200
        )

    return JsonResponse(
        {"error": "Method not allowed"},
        status=405
    )