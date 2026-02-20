from django.shortcuts import render

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'registration_success.html')
    else:
        form = RegistrationForm()
    return render(request, 'main/register.html', {'form': form})
