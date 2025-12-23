# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from .nlp_engine import parse_natural_query

class NaturalQueryAPI(APIView):
    def post(self, request):
        query_text = request.data.get("query")

        filters = parse_natural_query(query_text)

        qs = User.objects.filter(**filters)

        data = qs.values("id", "username", "is_active", "date_joined")

        return Response({
            "query": query_text,
            "parsed_filters": filters,
            "results": list(data)
        })
