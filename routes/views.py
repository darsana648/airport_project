from django.shortcuts import render, redirect
from .models import Airport, Route
from .forms import RouteForm, AirportForm, SearchForm, ShortestForm
import heapq


# ---------------- PATH FROM ROOT ---------------- #
def find_path(current, target, path=None, distance=0):
    if path is None:
        path = []

    path = path + [current.name]

    if current == target:
        return path, distance

    for route in current.from_routes.all():
        result = find_path(route.to_airport, target, path, distance + route.distance)
        if result:
            return result
    return None


def search_view(request):
    result = None

    if request.method == "POST":
        form = SearchForm(request.POST)
        if form.is_valid():
            target = form.cleaned_data['airport']

            try:
                root = Airport.objects.get(name='A')
                result = find_path(root, target)
            except:
                result = "Airport not found"
    else:
        form = SearchForm()

    return render(request, 'search.html', {'form': form, 'result': result})


# ---------------- LONGEST PATH ---------------- #
def find_longest(node):
    max_dist = 0

    for route in node.from_routes.all():
        dist = route.distance + find_longest(route.to_airport)
        max_dist = max(max_dist, dist)

    return max_dist


def longest_view(request):
    root = Airport.objects.get(name='A')
    distance = find_longest(root)

    return render(request, 'longest.html', {'distance': distance})


# ---------------- SHORTEST PATH ---------------- #
def dijkstra(start):
    distances = {start: 0}
    prev = {}
    queue = [(0, start)]

    while queue:
        curr_dist, curr_node = heapq.heappop(queue)

        for route in curr_node.from_routes.all():
            new_dist = curr_dist + route.distance

            if route.to_airport not in distances or new_dist < distances[route.to_airport]:
                distances[route.to_airport] = new_dist
                prev[route.to_airport] = curr_node
                heapq.heappush(queue, (new_dist, route.to_airport))

    return distances, prev


def shortest_view(request):
    result = None

    if request.method == "POST":
        form = ShortestForm(request.POST)
        if form.is_valid():
            start = form.cleaned_data['start']
            end = form.cleaned_data['end']

            distances, prev = dijkstra(start)

            path = []
            temp = end

            while temp in prev:
                path.insert(0, temp.name)
                temp = prev[temp]

            path.insert(0, start.name)

            result = (path, distances.get(end, "No path"))
    else:
        form = ShortestForm()

    return render(request, 'shortest.html', {'form': form, 'result': result})


# ---------------- ADD AIRPORT + ROUTE + TABLE ---------------- #
def add_route(request):
    airport_form = AirportForm()
    route_form = RouteForm()

    if request.method == "POST":

        # ADD AIRPORT
        if 'add_airport' in request.POST:
            airport_form = AirportForm(request.POST)
            if airport_form.is_valid():
                airport_form.save()
                return redirect('add_route')

        # ADD ROUTE
        elif 'add_route' in request.POST:
            route_form = RouteForm(request.POST)
            if route_form.is_valid():
                route_form.save()
                return redirect('add_route')

    # GET ALL ROUTES (FOR TABLE)
    routes = Route.objects.all()

    return render(request, 'add_route.html', {
        'airport_form': airport_form,
        'route_form': route_form,
        'routes': routes
    })