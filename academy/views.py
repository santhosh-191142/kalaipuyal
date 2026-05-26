from django.http import Http404
from django.shortcuts import redirect, render
from django.urls import reverse

services = {
    'silambam': {
        'slug': 'silambam',
        'title': 'Silambam',
        'headline': 'Master the art of traditional stick training',
        'description': 'Experience traditional Silambam with expert instructors, building strength, balance and cultural discipline.',
        'schedule': 'Sat & Sun | 5-6pm',
        'image_url': 'https://images.unsplash.com/photo-1521791136064-7986c2920216?auto=format&fit=crop&w=800&q=80',
        'button_text': 'Reserve a Spot',
        'features': [
            'Traditional stick fighting forms and graceful movement',
            'Body alignment, reflex training, and mindful stance',
            'Strength and coordination through patterned practice',
            'Heritage-based training for youth and adults',
        ],
        'url_name': 'silambam',
    },
    'classical-dance': {
        'slug': 'classical-dance',
        'title': 'Classical Dance',
        'headline': 'Refine your grace with traditional dance training',
        'description': 'Learn classical techniques, expressive storytelling, and stage-ready poise through structured lessons.',
        'schedule': 'Mon - Wed | 5:30-6:30pm',
        'image_url': 'https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=800&q=80',
        'button_text': 'Book Your Trial',
        'features': [
            'Footwork, rhythm, facial expression, and mudra technique',
            'Storytelling through heritage choreography',
            'Posture, flexibility, and emotional presence',
            'Performance readiness and confidence building',
        ],
        'url_name': 'classical_dance',
    },
    'western-dance': {
        'slug': 'western-dance',
        'title': 'Western Dance',
        'headline': 'Build energy and stage presence with modern dance',
        'description': 'Dance through western styles with vibrant choreography and expressive group work.',
        'schedule': 'Fri - Sun | 5:30-6:30pm',
        'image_url': 'https://images.unsplash.com/photo-1511988617509-a57c8a288659?auto=format&fit=crop&w=800&q=80',
        'button_text': 'Join the Class',
        'features': [
            'Dynamic choreography with modern flow',
            'Strength, rhythm, and performance training',
            'Technique for solos, duets, and group routines',
            'Confidence-building creative movement',
        ],
        'url_name': 'western_dance',
    },
    'folk-dance': {
        'slug': 'folk-dance',
        'title': 'Folk Dance',
        'headline': 'Celebrate cultural rhythm with lively folk training',
        'description': 'Join our folk dance classes to learn traditional dances, community rhythms and joyful movement.',
        'schedule': 'Thu | 5-6pm',
        'image_url': 'https://images.unsplash.com/photo-1515150144380-bca1708c9b2f?auto=format&fit=crop&w=800&q=80',
        'button_text': 'Sign Up Now',
        'features': [
            'Traditional folk rhythms and movement patterns',
            'Group harmony, storytelling, and cultural celebration',
            'Energetic choreography with community spirit',
            'Fun, expressive training for all ages',
        ],
        'url_name': 'folk_dance',
    },
}

service_order = [services[key] for key in services]

def home(request):
    return render(request, 'academy/index.html', {'services': service_order})

def about(request):
    return render(request, 'academy/about.html', {'services': service_order})

def contact(request):
    return render(request, 'academy/contact.html', {'services': service_order})

def service_detail(request, slug):
    service = services.get(slug)
    if not service:
        raise Http404('Service not found')
    return render(request, 'academy/service_detail.html', {'service': service, 'services': service_order})

def lead_submit(request):
    if request.method != 'POST':
        return redirect(reverse('home'))

    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    service = request.POST.get('service', '').strip()
    message = request.POST.get('message', '').strip()

    if not name or not email or not service:
        return render(
            request,
            'academy/lead_thanks.html',
            {
                'error': 'Please complete all required fields.',
                'name': name,
                'service': service,
                'message': message,
                'services': service_order,
            },
        )

    return render(
        request,
        'academy/lead_thanks.html',
        {'name': name, 'service': service, 'services': service_order},
    )
