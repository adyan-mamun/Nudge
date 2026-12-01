#pip  install requests   installing the module for the HTTP requests to the API

import pygame # for display
import sys     # for display
import json    # to be able to use the JS notation in python
from datetime import datetime, timedelta   # to understand schedules
from zoneinfo import ZoneInfo   # so that tz is in Australia


class Nudge:   # Overarching Class, just there for structure
    pass


class API_input(Nudge):     # will read JSON formatted messages for times and dates
    
    def __init__(self):  # all the major variables

        self.all_schedule = []
        self.all_task = []
        self.unscheduled_task_dict = {}
        # empty lists for all the inital data bfr its edited
        self.tz = ZoneInfo("Australia/Sydney") 


    def date_time_domain(self, service):

        self.service = service
        self.time_now = datetime.now(self.tz)
        self.time_four_weeks = self.time_now + timedelta(weeks=4)
        self.time_min = self.time_now.isoformat()
        self.time_max = self.time_four_weeks.isoformat()
    
        return self.time_min, self.time_max, self.time_now, self.time_four_weeks
        # all the values needed to make the thing update every day

    
    def fetch_event(self, data):

        page_token = None

        while True:      # fetchy fetchy
    
        # Pagination --> taking all the stuff it can and then getting the next page until fourweeks

            data = self.service.events().list(
                calendarId="primary",
                timeMin = self.time_now,
                timeMax = self.time_four_weeks,
                maxResults=2500,
                singleEvents=True,
                orderBy="startTime",
                pageToken=page_token
            ).execute()
            
            self.event.extend(data.get("items", []))

            page_token = data.get("nextPageToken")

            while not page_token:
                break

            return {
                "id": data.get("id"),
                "summary": data.get("title"),
                "description": data.get("notes"),
                "start": data.get("start"),
                "end": data.get("end"),
                "tz": self.date_time_domain(),
        }

        event.extend(data.get("items", []))

        page_token = data.get("nextPageToken")

    # the format and nessecary info is fetched individualy and stored in the new dict format

    
    def fetchnformat_tasks(self, data): # sm as fetchnformat_tasks - fr tasks

    # Pagination --> taking all the stuff it can and then getting the next page until fourweeks

        while True:                          # fetchy fetchy
            data = self.service.tasks().list(
                tasklist="@default",
                maxResults=100,
                showCompleted=False,

                pageToken = page_token

            ).execute()

            self.task.extend(data.get("items", []))

            page_token = data.get("nextPageToken")

            while not page_token:
                break


            return {                             # for mat :P
                "id": data.get("id"),
                "title": data.get("title"),
                "description": data.get("notes"),
                "status": data.get("status"),
                "due": data.get("due"),
                "updated": data.get("updated"),
                "parent_id": data.get("parent"),
                "url": data.get("webViewLink")}
        



    # the format and nessecary info is fetched individualy and stored in the new dict format
        
    
    def compile_all_schedule(self):    # compiling it

        for item in self.requests.get("items", []):

            event = self.fetchnformat_event(item)
            self.all_schedule.append(event)
        
        print(self.all_schedule)  # jst to check
        return self.all_schedule
    

    def compile_all_tasks(self):    # compiling it

        for item in self.requests.get("items", []):

            task = self.fetchnformat_tasks(item)
            self.all_task.append(task)


        print(self.all_task)  # jst to check
        return self.all_task
      

class user_input(API_input):  # will prompt users to answer relevant Qs
    
    # I have zero clue how to do this, ill do it later
    
    pass


class schedule_organiser(user_input): # will organise all aspects of schedule
    
    #'''for this, all i have to do is 
    #1. make a function that adds a priority to each dictionary(which i need to figure out how to make without making it too messy) ---> relatively easy
   #2. sort through both lists and make one big priority list ---> slightly harder, lowkey think should I should compile them before looking thorugh that priority variable'''

    def time_bfr_task(self, all_task):

        for task in all_task:

            self.date_time_domain()
            due = datetime.isoformat(task.get("due"))
            self.time_till_task = due - self.time_now
            
            return self.time_till_task
        
    def time_bfr_event(self, all_schedule):

        for event in self.all_schedule:

            self.date_time_domain()
            event_time = datetime.isoformat(event.get("start"))
            self.time_till_event = event_time - self.time_now



    def priority_task(self, all_task): 

    # sm variable will be defined through user input, need to make it first
       
        for task in all_task:
             
            if self.summative == True:
                priority += 3
                task.update({"priority": priority})
            elif self.summative == False:  # if its formative
                priority += 1
                task.update({"priority": priority})

            if self.HW == True:
                priority += 1
                task.update({"priority": priority})

            if self.time_till_task<= timedelta(day = 1):
                priority += 3
                task.update({"priority": priority})

            if self.time_till_task <= timedelta(day = 2):
                priority += 2
                task.update({"priority": priority})
            elif self.time_till_task <= timedelta(day = 3):
                priority += 1
                task.update({"priority": priority})

            if self.time_till_task >= timedelta(day = 4):
                priority += 0.5
                task.update({"priority": priority})

            if self.motivation == True:
                priority += 1
                task.update({"priority": priority})

            if self.motivation == False:
                priority += 1.5
                task.update({"priority": priority})

            return task
            
            
        return self.all_task


class task_prompter(schedule_organiser): # will prompt about tasks and health\
    
    # fr this imma jst compare the priorities and add prompt dates, then itll constantly look through and prompt when the time comes

    pass


class display_module(task_prompter): # will use pygame to display everything
    pass


'''while True:
    self.fetchnformat_event()
    self.fetchnformat_tasks()
    self.compile_all_schedule()
    self.compile_all_tasks()
    # update_time()
    # prompt_person()'''
