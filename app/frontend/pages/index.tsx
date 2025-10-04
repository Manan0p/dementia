import Link from 'next/link'
import Header from '../components/Header'
import { Button } from '../components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '../components/ui/card'
import { Brain, Zap, Shield, ArrowRight, Star, CheckCircle } from 'lucide-react'

export default function Home() {
  return (
    <div className="min-h-screen">
      <Header />
      
      {/* Hero Section */}
      <section className="relative px-4 py-24 text-center animate-fade-in">
        <div className="container mx-auto max-w-4xl">
          <div className="mb-6 inline-flex items-center rounded-full border border-border bg-secondary/50 px-4 py-2 text-sm text-muted-foreground backdrop-blur">
            <span className="mr-2">🧠</span>
            Try it before you commit
          </div>
          
          <h1 className="mb-6 text-5xl font-bold leading-tight md:text-6xl lg:text-7xl">
            The smart way to{' '}
            <span className="gradient-text">screen your mind</span>
          </h1>
          
          <p className="mx-auto mb-8 max-w-2xl text-lg text-muted-foreground md:text-xl">
            Experience the future of cognitive health with MindScreen's AI-driven
            assessments and advanced screening technology. Discover your cognitive
            health status with confidence and precision.
          </p>
          
          <div className="flex flex-col items-center gap-4 sm:flex-row sm:justify-center">
            <Button size="lg" className="glow-effect" asChild>
              <Link href="/consent">
                Get Started
                <ArrowRight className="ml-2 h-4 w-4" />
              </Link>
            </Button>
            <Button variant="outline" size="lg" asChild>
              <a href="http://localhost:8000/docs" target="_blank" rel="noreferrer">
                See How It Works
              </a>
            </Button>
          </div>
        </div>
      </section>
      
      {/* Features Section */}
      <section className="px-4 py-16">
        <div className="container mx-auto">
          <div className="mb-12 text-center">
            <div className="inline-flex items-center rounded-full border border-primary/20 bg-primary/10 px-4 py-2 text-sm text-primary mb-4">
              Features
            </div>
            <h2 className="text-3xl font-bold md:text-4xl mb-4">
              Powered by Advanced AI Technology
            </h2>
            <p className="text-muted-foreground max-w-2xl mx-auto">
              Our cutting-edge AI algorithms provide personalized cognitive 
              assessments and realistic screening experiences.
            </p>
          </div>
          
          <div className="grid gap-6 md:grid-cols-3">
            <Card className="animate-slide-in border-border/50 bg-card/50 backdrop-blur">
              <CardHeader>
                <div className="mb-2 flex h-12 w-12 items-center justify-center rounded-lg bg-primary/10">
                  <Brain className="h-6 w-6 text-primary" />
                </div>
                <CardTitle className="text-xl">AI-Powered Analysis</CardTitle>
                <CardDescription>
                  Advanced machine learning models analyze speech patterns, 
                  cognitive responses, and behavioral indicators.
                </CardDescription>
              </CardHeader>
            </Card>
            
            <Card className="animate-slide-in border-border/50 bg-card/50 backdrop-blur" style={{animationDelay: '0.1s'}}>
              <CardHeader>
                <div className="mb-2 flex h-12 w-12 items-center justify-center rounded-lg bg-primary/10">
                  <Zap className="h-6 w-6 text-primary" />
                </div>
                <CardTitle className="text-xl">Quick Assessment</CardTitle>
                <CardDescription>
                  Complete comprehensive cognitive screening in minutes, 
                  not hours, with our streamlined interface.
                </CardDescription>
              </CardHeader>
            </Card>
            
            <Card className="animate-slide-in border-border/50 bg-card/50 backdrop-blur" style={{animationDelay: '0.2s'}}>
              <CardHeader>
                <div className="mb-2 flex h-12 w-12 items-center justify-center rounded-lg bg-primary/10">
                  <Shield className="h-6 w-6 text-primary" />
                </div>
                <CardTitle className="text-xl">Privacy First</CardTitle>
                <CardDescription>
                  Your data is secure and private. All assessments are 
                  processed with enterprise-grade security measures.
                </CardDescription>
              </CardHeader>
            </Card>
          </div>
        </div>
      </section>
      
      {/* CTA Section */}
      <section className="px-4 py-16">
        <div className="container mx-auto text-center">
          <Card className="mx-auto max-w-2xl border-primary/20 bg-primary/5 backdrop-blur">
            <CardContent className="p-8">
              <h3 className="mb-4 text-2xl font-bold">
                Ready to start your cognitive assessment?
              </h3>
              <p className="mb-6 text-muted-foreground">
                Join thousands who have already discovered their cognitive health status.
                Screening aid only; consult with healthcare professionals for diagnosis.
              </p>
              <Button size="lg" className="glow-effect" asChild>
                <Link href="/consent">
                  Begin Assessment
                  <ArrowRight className="ml-2 h-4 w-4" />
                </Link>
              </Button>
            </CardContent>
          </Card>
        </div>
      </section>
      
      {/* Footer */}
      <footer className="border-t border-border/40 px-4 py-8">
        <div className="container mx-auto flex flex-col items-center justify-between gap-4 sm:flex-row">
          <div className="flex items-center space-x-2">
            <div className="h-6 w-6 rounded bg-primary flex items-center justify-center">
              <span className="text-primary-foreground font-bold text-sm">M</span>
            </div>
            <span className="font-semibold gradient-text">MindScreen</span>
          </div>
          <p className="text-sm text-muted-foreground">
            © 2024 MindScreen. For screening purposes only.
          </p>
        </div>
      </footer>
    </div>
  )
}
