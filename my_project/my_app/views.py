from django.shortcuts import render

def student_form(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        student_id = request.POST.get('student_id')
        major = request.POST.get('major')
        standing = request.POST.get('standing')
        languages = request.POST.getlist('languages')
        grad_year = request.POST.get('grad_year')
        comments = request.POST.get('comments')

        if not name or not student_id:
            return render(request, 'my_app/form.html', {
                'error': 'Student Name and Student ID are required.'
            })

        return render(request, 'my_app/results.html', {
            'name': name,
            'student_id': student_id,
            'major': major,
            'standing': standing,
            'languages': languages,
            'grad_year': grad_year,
            'comments': comments
        })

    return render(request, 'my_app/form.html')