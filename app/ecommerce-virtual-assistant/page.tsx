import ServiceLanding, { serviceMetadata } from "@/components/sections/ServiceLanding";
import { ECOMMERCE_VA_PAGE } from "@/lib/services-seo";

export const metadata = serviceMetadata(ECOMMERCE_VA_PAGE);

export default function EcommerceVirtualAssistantPage() {
  return <ServiceLanding page={ECOMMERCE_VA_PAGE} />;
}
