from django.core.management.base import BaseCommand
from accounts.models import Station
import json
class Command(BaseCommand):
    help = "Import Stations safely"
    def handle(self, *args, **options):
        with open('list_of_stations.json','r',encoding='utf-8') as file :
            data = json.load(file)
            for station in data:
                name = station["station_name"].strip().title()
                code = station["station_code"].strip().upper()
                obj,created= Station.objects.get_or_create(
                    defaults={'name':name,'code':code})
                self.stdout.write( self.style.SUCCESS("Successfully imported station")
                )