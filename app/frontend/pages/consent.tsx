import { useState } from 'react'
import Header from '../components/Header'
import { useRouter } from 'next/router'
import { Button } from '../components/ui/button'
import { Input } from '../components/ui/input'
import { Select } from '../components/ui/select'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '../components/ui/card'
import { CheckCircle, Shield, User, GraduationCap, Globe } from 'lucide-react'

export default function ConsentPage() {
  const [age, setAge] = useState(70)
  const [sex, setSex] = useState('F')
  const [edu, setEdu] = useState(12)
  const [lang, setLang] = useState('en')
  const [consent, setConsent] = useState(false)
  const [loading, setLoading] = useState(false)
  const router = useRouter()

  async function submit() {
    setLoading(true)
    try {
      const res = await fetch('http://localhost:8000/api/consent', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ age, sex, education_years: edu, primary_language: lang, consent })
      })
      const data = await res.json()
      const user_id = data.user_id
      const res2 = await fetch('http://localhost:8000/api/session/start', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_id, language: lang, device: 'web' })
      })
      const d2 = await res2.json()
      router.push(`/quick?session_id=${d2.session_id}`)
    } catch (error) {
      console.error('Error:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen">
      <Header />
      <div className="container mx-auto px-4 py-12">
        <div className="mx-auto max-w-2xl">
          <div className="text-center mb-8">
            <div className="inline-flex items-center rounded-full border border-primary/20 bg-primary/10 px-4 py-2 text-sm text-primary mb-4">
              <Shield className="mr-2 h-4 w-4" />
              Secure Assessment
            </div>
            <h1 className="text-3xl font-bold mb-4">Consent & Information</h1>
            <p className="text-muted-foreground">
              Please provide some basic information to personalize your cognitive assessment experience.
            </p>
          </div>

          <Card className="animate-fade-in">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <User className="h-5 w-5 text-primary" />
                Personal Information
              </CardTitle>
              <CardDescription>
                This information helps us provide more accurate assessments and is kept strictly confidential.
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-6">
              <div className="grid gap-6 md:grid-cols-2">
                <div className="space-y-2">
                  <label className="text-sm font-medium" htmlFor="age">
                    Age
                  </label>
                  <Input
                    id="age"
                    type="number"
                    value={age}
                    onChange={e => setAge(parseInt(e.target.value) || 0)}
                    min="18"
                    max="120"
                    className="bg-secondary/50"
                  />
                </div>
                
                <div className="space-y-2">
                  <label className="text-sm font-medium" htmlFor="sex">
                    Sex
                  </label>
                  <Select
                    id="sex"
                    value={sex}
                    onChange={e => setSex(e.target.value)}
                    className="bg-secondary/50"
                  >
                    <option value="F">Female</option>
                    <option value="M">Male</option>
                    <option value="Other">Other</option>
                  </Select>
                </div>
              </div>
              
              <div className="grid gap-6 md:grid-cols-2">
                <div className="space-y-2">
                  <label className="text-sm font-medium flex items-center gap-2" htmlFor="edu">
                    <GraduationCap className="h-4 w-4" />
                    Education (years)
                  </label>
                  <Input
                    id="edu"
                    type="number"
                    value={edu}
                    onChange={e => setEdu(parseInt(e.target.value) || 0)}
                    min="0"
                    max="30"
                    className="bg-secondary/50"
                  />
                </div>
                
                <div className="space-y-2">
                  <label className="text-sm font-medium flex items-center gap-2" htmlFor="lang">
                    <Globe className="h-4 w-4" />
                    Primary Language
                  </label>
                  <Select
                    id="lang"
                    value={lang}
                    onChange={e => setLang(e.target.value)}
                    className="bg-secondary/50"
                  >
                    <option value="en">English</option>
                    <option value="hi">हिंदी</option>
                    <option value="pa">ਪੰਜਾਬੀ</option>
                  </Select>
                </div>
              </div>
              
              <div className="space-y-4 pt-4 border-t border-border">
                <div className="flex items-start space-x-3">
                  <input
                    type="checkbox"
                    id="consent"
                    checked={consent}
                    onChange={e => setConsent(e.target.checked)}
                    className="mt-1 h-4 w-4 rounded border-input focus:ring-2 focus:ring-primary"
                  />
                  <div className="space-y-1">
                    <label htmlFor="consent" className="text-sm font-medium cursor-pointer">
                      Privacy Consent
                    </label>
                    <p className="text-sm text-muted-foreground">
                      I understand this is a screening tool only, not a medical diagnosis. 
                      I consent to the processing of my responses for assessment purposes. 
                      My data will be handled securely and used only for this screening.
                    </p>
                  </div>
                </div>
              </div>
              
              <div className="flex justify-center pt-6">
                <Button
                  onClick={submit}
                  disabled={!consent || loading}
                  size="lg"
                  className="glow-effect"
                >
                  {loading ? (
                    <div className="flex items-center gap-2">
                      <div className="h-4 w-4 animate-spin rounded-full border-2 border-background border-t-foreground" />
                      Setting up...
                    </div>
                  ) : (
                    <div className="flex items-center gap-2">
                      <CheckCircle className="h-4 w-4" />
                      Begin Assessment
                    </div>
                  )}
                </Button>
              </div>
            </CardContent>
          </Card>
          
          <div className="mt-8 text-center">
            <p className="text-sm text-muted-foreground">
              🔒 Your privacy is protected. All data is encrypted and processed securely.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
