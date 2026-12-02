// Jenkins Shared Library step: forgeDeploy(...)
def call(Map config = [:]) {
    def ns      = config.get('namespace', 'forge-platform')
    def release = config.get('release', 'forge-platform')
    def tag     = config.get('imageTag', 'latest')
    def values  = config.get('valuesFile', 'helm/forge-platform/values.yaml')

    echo "Rolling out ${release} (tag=${tag}) to namespace=${ns}"
    sh """
      helm upgrade --install ${release} helm/forge-platform \
        --namespace ${ns} --create-namespace \
        -f ${values} \
        --set services.beamPulse.image=ghcr.io/markankamaransheogarat-sys/beam-pulse:${tag} \
        --atomic --timeout 5m
    """
}
